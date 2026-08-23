"""
Synthetic Clinical-Notes Dataset Generator for Pharmacovigilance NLP.

Generates realistic de-identified clinical notes with various patterns:
  - Simple drug → side-effect reports
  - Negated symptoms ("denies rash")
  - Historical mentions ("rash last year")
  - Multi-drug, multi-event reports
  - Normal / no-event reports
  - Complex narratives with temporal markers

Each record includes the note text and expected structured labels for validation.
"""

import json
import os
import random
from datetime import datetime
from pathlib import Path

# ── Templates ─────────────────────────────────────────────────────────────

# Simple positive event
_SIMPLE_POSITIVE = [
    "Patient was prescribed {drug} {dose}. After {time}, patient developed {event}.",
    "Started {drug} {dose} for {condition}. {time} later, {event} was reported.",
    "Patient began {drug} {dose}. {event} appeared {time} after starting the medication.",
    "{drug} {dose} was initiated. Patient reported {event} {time} after the first dose.",
    "Following initiation of {drug} {dose}, patient experienced {event} within {time}.",
    "Patient received {drug} {dose}. {event} developed {time} after administration.",
    "Prescribed {drug} {dose}. Patient complained of {event} {time} subsequently.",
    "After starting {drug} {dose} for {condition}, patient noticed {event} {time} later.",
]

# Negated events
_NEGATED = [
    "Patient denies {event} after taking {drug} {dose}.",
    "No {event} reported since starting {drug} {dose}.",
    "Patient states no {event} or discomfort after {drug} {dose}.",
    "{drug} {dose} was well tolerated. Patient denies {event}.",
    "Patient has not experienced {event} since starting {drug} {dose}.",
    "No evidence of {event} following {drug} {dose} therapy.",
    "Patient reports no {event} after receiving {drug} {dose}.",
    "{drug} {dose} initiated. No {event} observed. Patient is comfortable.",
]

# Historical mention
_HISTORICAL = [
    "Patient has a history of {event} last year. Currently started {drug} {dose}. No new complaints.",
    "Past medical history includes {event}. Patient now on {drug} {dose} with no issues.",
    "Previously, patient experienced {event} years ago. Now prescribed {drug} {dose}. Stable.",
    "Known history of {event} before starting {drug} {dose}. No recurrence reported.",
    "Patient had {event} in childhood. Currently on {drug} {dose}. No adverse effects noted.",
    "Prior episode of {event} months ago, unrelated to current {drug} {dose} therapy.",
]

# Multi-drug, multi-event
_MULTI = [
    "Patient is on {drug1} {dose1} and {drug2} {dose2}. After {time}, developed {event1} and {event2}.",
    "Current medications include {drug1} {dose1}, {drug2} {dose2}. Patient reported {event1} {time} after starting therapy. Also noted {event2}.",
    "Started {drug1} {dose1} for {cond1} and {drug2} {dose2} for {cond2}. {time} later, {event1} appeared. {event2} also reported.",
    "Patient prescribed {drug1} {dose1} and {drug2} {dose2}. Developed {event1}, {event2} within {time}.",
]

# Normal / no event
_NORMAL = [
    "Patient started {drug} {dose} for {condition}. Follow-up after {time}. Tolerating well, no side effects reported.",
    "{drug} {dose} initiated for {condition}. Patient is comfortable. No complaints.",
    "Continued {drug} {dose}. Patient reports feeling better. No adverse reactions.",
    "Review visit. Patient on {drug} {dose}. All vitals normal. No adverse events to report.",
    "{drug} {dose} therapy ongoing. Good compliance. No side effects.",
]

# Complex narrative
_COMPLEX = [
    "Patient, a {age}-year-old {gender}, was admitted for {condition}. "
    "Prescribed {drug1} {dose1} and {drug2} {dose2}. On day {day}, patient developed {event1}. "
    "Dosage of {drug1} was reduced. However, {event2} appeared on day {day2}. "
    "Doctor suspects a possible drug reaction. Expert review requested.",

    "{age}-year-old {gender} patient with {condition} was started on {drug1} {dose1}. "
    "{drug2} {dose2} was added two days later. {event1} began {time} after starting {drug2}. "
    "Patient denies {neg_event}. Blood tests ordered. Monitoring continues.",

    "Patient presented with {condition}. Treatment: {drug1} {dose1}, {drug2} {dose2}. "
    "Prior history of {hist_event} (resolved). After {time} of treatment, new {event1} reported. "
    "{event2} also noted. Previous {hist_event} was unrelated to current medication.",
]

# ── Data pools ────────────────────────────────────────────────────────────

_DRUGS = [
    ("amoxicillin", "500 mg"), ("metformin", "500 mg"), ("aspirin", "75 mg"),
    ("ibuprofen", "400 mg"), ("ciprofloxacin", "500 mg"), ("paracetamol", "650 mg"),
    ("azithromycin", "250 mg"), ("omeprazole", "20 mg"), ("metoprolol", "50 mg"),
    ("atorvastatin", "20 mg"), ("losartan", "50 mg"), ("amlodipine", "5 mg"),
    ("doxycycline", "100 mg"), ("sertraline", "50 mg"), ("pantoprazole", "40 mg"),
    ("cetirizine", "10 mg"), ("lisinopril", "10 mg"), ("prednisolone", "10 mg"),
    ("diclofenac", "50 mg"), ("furosemide", "40 mg"), ("glimepiride", "2 mg"),
    ("montelukast", "10 mg"), ("tramadol", "50 mg"), ("warfarin", "5 mg"),
    ("gabapentin", "300 mg"), ("fluoxetine", "20 mg"), ("ranitidine", "150 mg"),
    ("clopidogrel", "75 mg"), ("metronidazole", "400 mg"), ("levofloxacin", "500 mg"),
    ("carbamazepine", "200 mg"), ("phenytoin", "100 mg"), ("salbutamol", "4 mg"),
    ("insulin", "10 units"), ("allopurinol", "100 mg"), ("sitagliptin", "100 mg"),
    ("rosuvastatin", "10 mg"), ("enalapril", "5 mg"), ("spironolactone", "25 mg"),
    ("clindamycin", "300 mg"), ("erythromycin", "250 mg"), ("lorazepam", "1 mg"),
    ("quetiapine", "25 mg"), ("olanzapine", "5 mg"), ("levothyroxine", "50 mcg"),
    ("propranolol", "40 mg"), ("domperidone", "10 mg"), ("fluconazole", "150 mg"),
    ("hydroxychloroquine", "200 mg"), ("dexamethasone", "4 mg"),
]

_EVENTS_MILD = [
    "nausea", "headache", "dizziness", "drowsiness", "rash", "itching",
    "dry mouth", "fatigue", "constipation", "bloating", "cough",
    "loss of appetite", "insomnia", "mild diarrhea", "anxiety",
]

_EVENTS_MODERATE = [
    "vomiting", "abdominal pain", "hives", "tremor", "tachycardia",
    "hypotension", "confusion", "muscle weakness", "blurred vision",
    "allergic reaction", "edema", "bleeding",
]

_EVENTS_SEVERE = [
    "facial swelling", "seizure", "syncope", "hypoglycemia",
    "bronchospasm", "nephrotoxicity", "thrombocytopenia",
    "gi bleeding", "arrhythmia", "chest pain",
]

_EVENTS_CRITICAL = [
    "anaphylaxis", "stevens-johnson syndrome", "hepatotoxicity",
    "rhabdomyolysis", "respiratory depression", "lactic acidosis",
    "heart failure",
]

_CONDITIONS = [
    "hypertension", "type 2 diabetes", "respiratory infection",
    "urinary tract infection", "migraine", "bronchial asthma",
    "gastroesophageal reflux", "depression", "anxiety disorder",
    "osteoarthritis", "fever", "pneumonia", "skin infection",
    "hyperlipidemia", "atrial fibrillation", "epilepsy",
    "hypothyroidism", "gout", "allergic rhinitis", "chronic pain",
]

_TIMES = [
    "two days", "three days", "one day", "one week", "48 hours",
    "24 hours", "72 hours", "four days", "five days", "a few hours",
    "several hours", "two weeks", "the next day", "36 hours",
]

_AGES = list(range(18, 80))
_GENDERS = ["male", "female"]


def _pick(seq):
    return random.choice(seq)


def _pick_drug():
    return random.choice(_DRUGS)


def _pick_event(severity=None):
    if severity == "MILD":
        return _pick(_EVENTS_MILD)
    elif severity == "MODERATE":
        return _pick(_EVENTS_MODERATE)
    elif severity == "SEVERE":
        return _pick(_EVENTS_SEVERE)
    elif severity == "CRITICAL":
        return _pick(_EVENTS_CRITICAL)
    pool = _EVENTS_MILD + _EVENTS_MODERATE + _EVENTS_SEVERE
    return _pick(pool)


# ── Record generators ─────────────────────────────────────────────────────

def _gen_simple_positive():
    drug, dose = _pick_drug()
    event = _pick_event()
    time = _pick(_TIMES)
    cond = _pick(_CONDITIONS)
    tmpl = _pick(_SIMPLE_POSITIVE)
    text = tmpl.format(drug=drug.title(), dose=dose, event=event, time=time, condition=cond)
    return text, {
        "type": "POSITIVE",
        "drugs": [drug],
        "events": [{"reaction": event, "context": "CURRENT"}],
        "has_temporal": True,
    }


def _gen_negated():
    drug, dose = _pick_drug()
    event = _pick_event("MILD")
    tmpl = _pick(_NEGATED)
    text = tmpl.format(drug=drug.title(), dose=dose, event=event)
    return text, {
        "type": "NEGATED",
        "drugs": [drug],
        "events": [{"reaction": event, "context": "NEGATED"}],
        "has_temporal": False,
    }


def _gen_historical():
    drug, dose = _pick_drug()
    event = _pick_event("MILD")
    tmpl = _pick(_HISTORICAL)
    text = tmpl.format(drug=drug.title(), dose=dose, event=event)
    return text, {
        "type": "HISTORICAL",
        "drugs": [drug],
        "events": [{"reaction": event, "context": "HISTORICAL"}],
        "has_temporal": False,
    }


def _gen_multi():
    d1, dose1 = _pick_drug()
    d2, dose2 = _pick_drug()
    while d2 == d1:
        d2, dose2 = _pick_drug()
    ev1 = _pick_event()
    ev2 = _pick_event()
    while ev2 == ev1:
        ev2 = _pick_event()
    time = _pick(_TIMES)
    c1 = _pick(_CONDITIONS)
    c2 = _pick(_CONDITIONS)
    tmpl = _pick(_MULTI)
    text = tmpl.format(
        drug1=d1.title(), dose1=dose1, drug2=d2.title(), dose2=dose2,
        event1=ev1, event2=ev2, time=time, cond1=c1, cond2=c2,
    )
    return text, {
        "type": "MULTI",
        "drugs": [d1, d2],
        "events": [
            {"reaction": ev1, "context": "CURRENT"},
            {"reaction": ev2, "context": "CURRENT"},
        ],
        "has_temporal": True,
    }


def _gen_normal():
    drug, dose = _pick_drug()
    cond = _pick(_CONDITIONS)
    time = _pick(_TIMES)
    tmpl = _pick(_NORMAL)
    text = tmpl.format(drug=drug.title(), dose=dose, condition=cond, time=time)
    return text, {
        "type": "NORMAL",
        "drugs": [drug],
        "events": [],
        "has_temporal": False,
    }


def _gen_complex():
    d1, dose1 = _pick_drug()
    d2, dose2 = _pick_drug()
    while d2 == d1:
        d2, dose2 = _pick_drug()
    ev1 = _pick_event("MODERATE")
    ev2 = _pick_event("SEVERE")
    neg_ev = _pick_event("MILD")
    hist_ev = _pick_event("MILD")
    age = _pick(_AGES)
    gender = _pick(_GENDERS)
    cond = _pick(_CONDITIONS)
    time = _pick(_TIMES)
    tmpl = _pick(_COMPLEX)
    text = tmpl.format(
        drug1=d1.title(), dose1=dose1, drug2=d2.title(), dose2=dose2,
        event1=ev1, event2=ev2, neg_event=neg_ev, hist_event=hist_ev,
        age=age, gender=gender, condition=cond, time=time,
        day=random.randint(2, 5), day2=random.randint(4, 8),
    )
    return text, {
        "type": "COMPLEX",
        "drugs": [d1, d2],
        "events": [
            {"reaction": ev1, "context": "CURRENT"},
            {"reaction": ev2, "context": "CURRENT"},
        ],
        "has_temporal": True,
    }


# ── Main generator ────────────────────────────────────────────────────────

def generate_dataset(
    n: int = 500,
    seed: int = 42,
    output_path: str | None = None,
) -> list[dict]:
    """
    Generate *n* synthetic clinical notes with labels.

    Distribution (approximate):
      - 30% Simple positive reports
      - 15% Negated symptoms
      - 10% Historical mentions
      - 15% Multi-drug/event
      - 15% Normal (no event)
      - 15% Complex narratives
    """
    random.seed(seed)

    generators = [
        (_gen_simple_positive, 0.30),
        (_gen_negated, 0.15),
        (_gen_historical, 0.10),
        (_gen_multi, 0.15),
        (_gen_normal, 0.15),
        (_gen_complex, 0.15),
    ]

    records: list[dict] = []
    for i in range(n):
        # Pick generator based on distribution
        r = random.random()
        cumulative = 0.0
        gen_fn = _gen_simple_positive
        for fn, prob in generators:
            cumulative += prob
            if r <= cumulative:
                gen_fn = fn
                break

        text, labels = gen_fn()
        records.append({
            "id": i + 1,
            "text": text,
            "source": random.choice([
                "Clinical Note", "Patient Feedback",
                "Discharge Summary", "Pharmacist Report",
                "Post-Market Report",
            ]),
            "expected_labels": labels,
            "generated_at": datetime.now().isoformat(),
        })

    # Save if path provided
    if output_path:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
        print(f"✅ Generated {len(records)} synthetic clinical notes → {output_path}")

    return records


# ── CLI entry ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    out = str(
        Path(__file__).parent / "training_data" / "synthetic_clinical_notes.json"
    )
    generate_dataset(n=500, output_path=out)
