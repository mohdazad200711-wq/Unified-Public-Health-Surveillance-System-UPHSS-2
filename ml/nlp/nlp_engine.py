"""
Pharmacovigilance NLP Engine — Core Pipeline.

Processes de-identified clinical notes to extract drug names, adverse events,
temporal relationships, negation context, and severity assessments. Produces
structured pharmacovigilance reports for human-in-the-loop review.

Pipeline:
    Raw text → Clean → Sentence split → Entity recognition → Negation check
    → Historical check → Relation extraction → Severity → Confidence → Summary
"""

import re
from typing import Any

from ml.nlp.dictionaries import (
    ADVERSE_EVENTS_DATABASE,
    DOSAGE_UNITS,
    HISTORICAL_CUES,
    NEGATION_CUES,
    SEVERITY_ORDER,
    TEMPORAL_CUES,
    build_adverse_event_lookup,
    build_drug_lookup,
)

# Build lookups once at module load
_DRUG_LOOKUP = build_drug_lookup()
_EVENT_LOOKUP = build_adverse_event_lookup()


# ── Text Preprocessing ────────────────────────────────────────────────────

def preprocess_text(text: str) -> str:
    """Clean and normalise clinical text for NLP processing."""
    text = text.strip()
    # Normalise unicode quotes, dashes, etc.
    text = text.replace("\u2018", "'").replace("\u2019", "'")
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    # Collapse whitespace
    text = re.sub(r"\s+", " ", text)
    return text


def split_sentences(text: str) -> list[str]:
    """Split text into sentences using common delimiters."""
    # Split on period, semicolon or newline followed by space+capital or end
    parts = re.split(r"(?<=[.;!?])\s+(?=[A-Z])|(?<=\.)\s*\n", text)
    # Also split on explicit newlines
    result: list[str] = []
    for part in parts:
        for sub in part.split("\n"):
            sub = sub.strip()
            if sub:
                result.append(sub)
    return result if result else [text]


# ── Entity Recognition ────────────────────────────────────────────────────

def _find_entities_in_text(
    text_lower: str, lookup: dict[str, str]
) -> list[dict[str, Any]]:
    """Find all dictionary entries in text, returning canonical name + span."""
    found: list[dict[str, Any]] = []
    seen_canonical: set[str] = set()

    # Sort by length descending so longer phrases match first
    for term, canonical in sorted(lookup.items(), key=lambda x: -len(x[0])):
        # Word-boundary match
        pattern = r"(?<![a-z])" + re.escape(term) + r"(?![a-z])"
        for m in re.finditer(pattern, text_lower):
            if canonical not in seen_canonical:
                found.append({
                    "canonical": canonical,
                    "matched_text": m.group(),
                    "start": m.start(),
                    "end": m.end(),
                })
                seen_canonical.add(canonical)
    return found


def extract_drugs(text: str) -> list[dict[str, Any]]:
    """Identify drug mentions in text."""
    return _find_entities_in_text(text.lower(), _DRUG_LOOKUP)


def extract_adverse_events(text: str) -> list[dict[str, Any]]:
    """Identify adverse-event mentions in text."""
    return _find_entities_in_text(text.lower(), _EVENT_LOOKUP)


def extract_dosages(text: str) -> list[dict[str, Any]]:
    """Extract dosage mentions (e.g. '500 mg', '2 tablets')."""
    pattern = r"\b(\d+(?:\.\d+)?)\s*(" + "|".join(
        re.escape(u) for u in DOSAGE_UNITS
    ) + r")\b"
    results: list[dict[str, Any]] = []
    for m in re.finditer(pattern, text.lower()):
        results.append({
            "value": m.group(1),
            "unit": m.group(2),
            "full": m.group(),
            "start": m.start(),
            "end": m.end(),
        })
    return results


def extract_temporal_markers(text: str) -> list[dict[str, Any]]:
    """Find temporal cues that suggest drug→event timing."""
    results: list[dict[str, Any]] = []
    text_lower = text.lower()
    seen: set[str] = set()
    for cue in sorted(TEMPORAL_CUES, key=len, reverse=True):
        if cue in seen:
            continue
        pattern = r"(?<![a-z])" + re.escape(cue) + r"(?![a-z])"
        for m in re.finditer(pattern, text_lower):
            results.append({
                "cue": cue,
                "start": m.start(),
                "end": m.end(),
            })
            seen.add(cue)
    return results


# ── Negation Detection ────────────────────────────────────────────────────

def _is_negated(entity_start: int, text_lower: str) -> bool:
    """
    Check whether the entity at *entity_start* falls within a negation window.

    Strategy: look backwards up to 60 chars before the entity for any negation
    cue. If found AND there is no sentence break between the cue and the
    entity, consider it negated.
    """
    window_start = max(0, entity_start - 60)
    window = text_lower[window_start:entity_start]

    for cue in sorted(NEGATION_CUES, key=len, reverse=True):
        pattern = r"(?<![a-z])" + re.escape(cue) + r"(?![a-z])"
        if re.search(pattern, window):
            # Make sure no sentence break between cue and entity
            between = text_lower[window_start:entity_start]
            if not re.search(r"[.!?;]", between[between.rfind(cue):]):
                return True
    return False


def _is_historical(entity_start: int, text_lower: str) -> bool:
    """Check if the entity is mentioned in a historical / past context."""
    window_start = max(0, entity_start - 80)
    window = text_lower[window_start:entity_start]

    for cue in sorted(HISTORICAL_CUES, key=len, reverse=True):
        if cue in window:
            between = window[window.find(cue):]
            if not re.search(r"[.!?;]", between):
                return True
    return False


# ── Relation Extraction ───────────────────────────────────────────────────

def _has_temporal_link(
    drug_pos: int, event_pos: int, temporals: list[dict], text_len: int
) -> bool:
    """Check if a temporal cue appears between or near the drug–event pair."""
    lo = min(drug_pos, event_pos)
    hi = max(drug_pos, event_pos)
    # Extend range slightly beyond exact span
    lo_ext = max(0, lo - 30)
    hi_ext = min(text_len, hi + 30)
    for t in temporals:
        if lo_ext <= t["start"] <= hi_ext:
            return True
    return False


def extract_relations(
    drugs: list[dict],
    events: list[dict],
    temporals: list[dict],
    text: str,
) -> list[dict[str, Any]]:
    """
    Pair each adverse event with the most likely causal drug.

    Heuristic rules:
    1. Prefer drug–event pairs connected by a temporal cue.
    2. Otherwise pick the closest drug mention by character distance.
    3. If no drug is found, mark the event as unlinked.
    """
    text_lower = text.lower()
    text_len = len(text_lower)
    relations: list[dict[str, Any]] = []

    for ev in events:
        # Skip negated or historical events
        if _is_negated(ev["start"], text_lower):
            relations.append({
                "drug": None,
                "event": ev["canonical"],
                "context": "NEGATED",
                "temporal": False,
            })
            continue

        if _is_historical(ev["start"], text_lower):
            relations.append({
                "drug": None,
                "event": ev["canonical"],
                "context": "HISTORICAL",
                "temporal": False,
            })
            continue

        if not drugs:
            relations.append({
                "drug": "UNKNOWN",
                "event": ev["canonical"],
                "context": "CURRENT",
                "temporal": False,
            })
            continue

        # Find best-matching drug
        best_drug = None
        best_score = -1
        for dr in drugs:
            dist = abs(ev["start"] - dr["start"])
            has_temp = _has_temporal_link(
                dr["start"], ev["start"], temporals, text_len
            )
            # Lower distance + temporal link = higher score
            score = (1 / (dist + 1)) * 1000 + (500 if has_temp else 0)
            if score > best_score:
                best_score = score
                best_drug = dr
                best_temporal = has_temp

        relations.append({
            "drug": best_drug["canonical"] if best_drug else "UNKNOWN",
            "event": ev["canonical"],
            "context": "CURRENT",
            "temporal": best_temporal if best_drug else False,
        })

    return relations


# ── Severity & Signal Assessment ──────────────────────────────────────────

def assess_severity(
    relations: list[dict],
) -> tuple[str, bool, bool]:
    """
    Compute overall severity and signal/review flags.

    Returns (overall_severity, signal_flag, expert_review_required).
    """
    current_events = [
        r for r in relations if r["context"] == "CURRENT"
    ]
    if not current_events:
        return "NONE", False, False

    max_sev = 0
    for r in current_events:
        event_info = ADVERSE_EVENTS_DATABASE.get(r["event"], {})
        sev_level = SEVERITY_ORDER.get(
            event_info.get("severity", "MILD"), 1
        )
        max_sev = max(max_sev, sev_level)

    sev_label = {1: "MILD", 2: "MODERATE", 3: "SEVERE", 4: "CRITICAL"}.get(
        max_sev, "MILD"
    )

    # Signal flag rules
    signal = False
    review = False
    if max_sev >= 3:                       # SEVERE or CRITICAL
        signal = True
        review = True
    elif max_sev >= 2 and len(current_events) >= 3:  # MODERATE + many events
        signal = True
        review = True
    elif len(current_events) >= 4:          # many MILD events
        signal = True
        review = True
    elif max_sev >= 2:
        review = True

    return sev_label, signal, review


# ── Confidence Scoring ────────────────────────────────────────────────────

def compute_confidence(
    drugs: list[dict],
    events: list[dict],
    relations: list[dict],
    temporals: list[dict],
    text: str,
) -> float:
    """
    Confidence ∈ [0.0, 1.0] indicating how reliably the model extracted
    information. Higher when: drugs found, events clear, temporal link present,
    text is sufficiently long and coherent.
    """
    score = 0.0
    current_rels = [r for r in relations if r["context"] == "CURRENT"]

    # Drug detection confidence
    if drugs:
        score += 0.25
    # Event detection
    if events:
        score += 0.20
    # Current (non-negated/non-historical) events found
    if current_rels:
        score += 0.15
    # Temporal link present
    if any(r.get("temporal") for r in current_rels):
        score += 0.15
    # Text quality — longer text = more context
    word_count = len(text.split())
    if word_count >= 15:
        score += 0.10
    elif word_count >= 8:
        score += 0.05
    # Drug–event pair exists
    if current_rels and any(r["drug"] and r["drug"] != "UNKNOWN" for r in current_rels):
        score += 0.15

    return round(min(score, 1.0), 2)


# ── Summary Generation ────────────────────────────────────────────────────

def generate_summary(
    drugs: list[dict],
    relations: list[dict],
    overall_severity: str,
    signal_flag: bool,
    source: str,
) -> str:
    """Create a human-readable one-paragraph summary."""
    current_rels = [r for r in relations if r["context"] == "CURRENT"]
    negated = [r for r in relations if r["context"] == "NEGATED"]
    historical = [r for r in relations if r["context"] == "HISTORICAL"]

    drug_names = list({d["canonical"].title() for d in drugs}) or ["No drugs identified"]
    event_names = list({r["event"].title() for r in current_rels})

    parts: list[str] = []

    parts.append(
        f"Analysis of {source.lower()} identified "
        f"{len(drugs)} drug(s) ({', '.join(drug_names)})"
    )

    if current_rels:
        parts.append(
            f" with {len(current_rels)} active adverse event(s) detected"
            f" ({', '.join(event_names)})"
        )
    else:
        parts.append(" with no active adverse events detected")

    parts.append(f". Overall severity: {overall_severity}.")

    if negated:
        neg_events = [r["event"].title() for r in negated]
        parts.append(
            f" {len(negated)} mentioned symptom(s) were negated"
            f" ({', '.join(neg_events)}) and excluded from analysis."
        )

    if historical:
        hist_events = [r["event"].title() for r in historical]
        parts.append(
            f" {len(historical)} symptom(s) identified as historical"
            f" ({', '.join(hist_events)}) and excluded."
        )

    if signal_flag:
        parts.append(
            " Safety signal flagged — expert pharmacovigilance review required."
        )
    else:
        parts.append(" No immediate safety signal. Routine monitoring advised.")

    return "".join(parts)


# ── Main Pipeline ─────────────────────────────────────────────────────────

def run_pipeline(text: str, source: str = "Clinical Note") -> dict[str, Any]:
    """
    Execute the full NLP pharmacovigilance pipeline on *text*.

    Returns a dict that matches the AdverseEventAnalyzeResponse schema:
        source, identified_drugs, adverse_events, total_adverse_events_count,
        overall_severity, signal_flag, confidence_score,
        expert_review_required, summary
    """
    # Step 1: Preprocess
    clean = preprocess_text(text)

    # Step 2: Entity extraction
    drugs = extract_drugs(clean)
    events = extract_adverse_events(clean)
    dosages = extract_dosages(clean)
    temporals = extract_temporal_markers(clean)

    # Step 3: Relation extraction (drug ↔ event with negation/history checks)
    relations = extract_relations(drugs, events, temporals, clean)

    # Step 4: Severity assessment
    overall_severity, signal_flag, expert_review = assess_severity(relations)

    # Step 5: Confidence
    confidence = compute_confidence(drugs, events, relations, temporals, clean)

    # Step 6: Summary
    summary = generate_summary(
        drugs, relations, overall_severity, signal_flag, source
    )

    # Build active (non-negated, non-historical) event list for response
    current_events: list[dict[str, str]] = []
    seen: set[str] = set()
    for r in relations:
        if r["context"] == "CURRENT" and r["event"] not in seen:
            event_info = ADVERSE_EVENTS_DATABASE.get(r["event"], {})
            current_events.append({
                "reaction": r["event"],
                "severity": event_info.get("severity", "MILD"),
            })
            seen.add(r["event"])

    return {
        "source": source,
        "identified_drugs": [d["canonical"].title() for d in drugs],
        "adverse_events": current_events,
        "total_adverse_events_count": len(current_events),
        "overall_severity": overall_severity,
        "signal_flag": signal_flag,
        "confidence_score": confidence,
        "expert_review_required": expert_review,
        "summary": summary,
    }
