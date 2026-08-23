"""
Pharmacovigilance NLP — Drug & Adverse-Event Dictionaries.

Contains comprehensive lookup tables for drug names, adverse events with
severity classifications, negation cues, temporal markers, and historical
context patterns used by the NLP engine.
"""

# ---------------------------------------------------------------------------
# Drug Dictionary — name: {category, common_doses, brand_names}
# ---------------------------------------------------------------------------
DRUG_DATABASE: dict = {
    # Antibiotics
    "amoxicillin":      {"category": "antibiotic",        "brand": ["amoxil", "moxatag"]},
    "azithromycin":     {"category": "antibiotic",        "brand": ["zithromax", "azithral"]},
    "ciprofloxacin":    {"category": "antibiotic",        "brand": ["cipro", "ciplox"]},
    "doxycycline":      {"category": "antibiotic",        "brand": ["vibramycin"]},
    "metronidazole":    {"category": "antibiotic",        "brand": ["flagyl"]},
    "ceftriaxone":      {"category": "antibiotic",        "brand": ["rocephin"]},
    "levofloxacin":     {"category": "antibiotic",        "brand": ["levaquin"]},
    "clindamycin":      {"category": "antibiotic",        "brand": ["cleocin"]},
    "erythromycin":     {"category": "antibiotic",        "brand": ["erythrocin"]},
    "penicillin":       {"category": "antibiotic",        "brand": ["pen-vk"]},
    "ampicillin":       {"category": "antibiotic",        "brand": ["principen"]},
    "trimethoprim":     {"category": "antibiotic",        "brand": ["primsol"]},
    "sulfamethoxazole": {"category": "antibiotic",        "brand": ["bactrim"]},
    "nitrofurantoin":   {"category": "antibiotic",        "brand": ["macrobid"]},
    "vancomycin":       {"category": "antibiotic",        "brand": ["vancocin"]},
    "gentamicin":       {"category": "antibiotic",        "brand": ["garamycin"]},

    # Analgesics / NSAIDs
    "paracetamol":      {"category": "analgesic",         "brand": ["tylenol", "crocin", "dolo"]},
    "acetaminophen":    {"category": "analgesic",         "brand": ["tylenol"]},
    "ibuprofen":        {"category": "nsaid",             "brand": ["advil", "brufen"]},
    "aspirin":          {"category": "nsaid",             "brand": ["disprin", "ecosprin"]},
    "naproxen":         {"category": "nsaid",             "brand": ["aleve", "naprosyn"]},
    "diclofenac":       {"category": "nsaid",             "brand": ["voltaren", "voveran"]},
    "celecoxib":        {"category": "nsaid",             "brand": ["celebrex"]},
    "tramadol":         {"category": "opioid_analgesic",  "brand": ["ultram"]},
    "morphine":         {"category": "opioid_analgesic",  "brand": ["ms contin"]},
    "codeine":          {"category": "opioid_analgesic",  "brand": ["tylenol 3"]},

    # Antidiabetics
    "metformin":        {"category": "antidiabetic",      "brand": ["glucophage", "glycomet"]},
    "glimepiride":      {"category": "antidiabetic",      "brand": ["amaryl"]},
    "glipizide":        {"category": "antidiabetic",      "brand": ["glucotrol"]},
    "glyburide":        {"category": "antidiabetic",      "brand": ["diabeta"]},
    "sitagliptin":      {"category": "antidiabetic",      "brand": ["januvia"]},
    "pioglitazone":     {"category": "antidiabetic",      "brand": ["actos"]},
    "insulin":          {"category": "antidiabetic",      "brand": ["humulin", "novolog"]},
    "empagliflozin":    {"category": "antidiabetic",      "brand": ["jardiance"]},
    "dapagliflozin":    {"category": "antidiabetic",      "brand": ["farxiga"]},

    # Cardiovascular
    "amlodipine":       {"category": "antihypertensive",  "brand": ["norvasc", "amlong"]},
    "losartan":         {"category": "antihypertensive",  "brand": ["cozaar"]},
    "enalapril":        {"category": "ace_inhibitor",     "brand": ["vasotec"]},
    "lisinopril":       {"category": "ace_inhibitor",     "brand": ["zestril"]},
    "ramipril":         {"category": "ace_inhibitor",     "brand": ["altace"]},
    "atenolol":         {"category": "beta_blocker",      "brand": ["tenormin"]},
    "metoprolol":       {"category": "beta_blocker",      "brand": ["lopressor"]},
    "propranolol":      {"category": "beta_blocker",      "brand": ["inderal"]},
    "diltiazem":        {"category": "calcium_blocker",   "brand": ["cardizem"]},
    "verapamil":        {"category": "calcium_blocker",   "brand": ["calan"]},
    "furosemide":       {"category": "diuretic",          "brand": ["lasix"]},
    "hydrochlorothiazide": {"category": "diuretic",       "brand": ["microzide"]},
    "spironolactone":   {"category": "diuretic",          "brand": ["aldactone"]},
    "clopidogrel":      {"category": "antiplatelet",      "brand": ["plavix"]},
    "warfarin":         {"category": "anticoagulant",     "brand": ["coumadin"]},
    "heparin":          {"category": "anticoagulant",     "brand": ["hep-lock"]},
    "atorvastatin":     {"category": "statin",            "brand": ["lipitor"]},
    "rosuvastatin":     {"category": "statin",            "brand": ["crestor"]},
    "simvastatin":      {"category": "statin",            "brand": ["zocor"]},
    "digoxin":          {"category": "cardiac_glycoside", "brand": ["lanoxin"]},

    # Respiratory
    "salbutamol":       {"category": "bronchodilator",    "brand": ["ventolin", "asthalin"]},
    "albuterol":        {"category": "bronchodilator",    "brand": ["proventil"]},
    "montelukast":      {"category": "leukotriene_inhibitor", "brand": ["singulair"]},
    "theophylline":     {"category": "bronchodilator",    "brand": ["theo-dur"]},
    "budesonide":       {"category": "corticosteroid",    "brand": ["pulmicort"]},
    "fluticasone":      {"category": "corticosteroid",    "brand": ["flovent"]},

    # Gastrointestinal
    "omeprazole":       {"category": "ppi",               "brand": ["prilosec"]},
    "pantoprazole":     {"category": "ppi",               "brand": ["protonix"]},
    "ranitidine":       {"category": "h2_blocker",        "brand": ["zantac"]},
    "domperidone":      {"category": "antiemetic",        "brand": ["motilium"]},
    "ondansetron":      {"category": "antiemetic",        "brand": ["zofran"]},
    "metoclopramide":   {"category": "prokinetic",        "brand": ["reglan"]},
    "loperamide":       {"category": "antidiarrheal",     "brand": ["imodium"]},
    "mesalamine":       {"category": "anti_inflammatory", "brand": ["asacol"]},

    # CNS / Psychiatry
    "diazepam":         {"category": "benzodiazepine",    "brand": ["valium"]},
    "lorazepam":        {"category": "benzodiazepine",    "brand": ["ativan"]},
    "alprazolam":       {"category": "benzodiazepine",    "brand": ["xanax"]},
    "sertraline":       {"category": "ssri",              "brand": ["zoloft"]},
    "fluoxetine":       {"category": "ssri",              "brand": ["prozac"]},
    "escitalopram":     {"category": "ssri",              "brand": ["lexapro"]},
    "amitriptyline":    {"category": "tca",               "brand": ["elavil"]},
    "carbamazepine":    {"category": "anticonvulsant",    "brand": ["tegretol"]},
    "phenytoin":        {"category": "anticonvulsant",    "brand": ["dilantin"]},
    "valproate":        {"category": "anticonvulsant",    "brand": ["depakote"]},
    "levetiracetam":    {"category": "anticonvulsant",    "brand": ["keppra"]},
    "gabapentin":       {"category": "anticonvulsant",    "brand": ["neurontin"]},
    "pregabalin":       {"category": "anticonvulsant",    "brand": ["lyrica"]},
    "haloperidol":      {"category": "antipsychotic",     "brand": ["haldol"]},
    "olanzapine":       {"category": "antipsychotic",     "brand": ["zyprexa"]},
    "risperidone":      {"category": "antipsychotic",     "brand": ["risperdal"]},
    "quetiapine":       {"category": "antipsychotic",     "brand": ["seroquel"]},
    "lithium":          {"category": "mood_stabilizer",   "brand": ["lithobid"]},
    "zolpidem":         {"category": "sedative",          "brand": ["ambien"]},

    # Corticosteroids (systemic)
    "prednisolone":     {"category": "corticosteroid",    "brand": ["omnacortil"]},
    "prednisone":       {"category": "corticosteroid",    "brand": ["deltasone"]},
    "dexamethasone":    {"category": "corticosteroid",    "brand": ["decadron"]},
    "hydrocortisone":   {"category": "corticosteroid",    "brand": ["cortef"]},
    "methylprednisolone": {"category": "corticosteroid",  "brand": ["medrol"]},

    # Antihistamines
    "cetirizine":       {"category": "antihistamine",     "brand": ["zyrtec"]},
    "loratadine":       {"category": "antihistamine",     "brand": ["claritin"]},
    "diphenhydramine":  {"category": "antihistamine",     "brand": ["benadryl"]},
    "fexofenadine":     {"category": "antihistamine",     "brand": ["allegra"]},
    "chlorpheniramine": {"category": "antihistamine",     "brand": ["chlor-trimeton"]},

    # Antifungals
    "fluconazole":      {"category": "antifungal",        "brand": ["diflucan"]},
    "clotrimazole":     {"category": "antifungal",        "brand": ["lotrimin"]},
    "ketoconazole":     {"category": "antifungal",        "brand": ["nizoral"]},
    "itraconazole":     {"category": "antifungal",        "brand": ["sporanox"]},

    # Antivirals
    "acyclovir":        {"category": "antiviral",         "brand": ["zovirax"]},
    "oseltamivir":      {"category": "antiviral",         "brand": ["tamiflu"]},
    "remdesivir":       {"category": "antiviral",         "brand": ["veklury"]},
    "favipiravir":      {"category": "antiviral",         "brand": ["avigan"]},

    # Antimalarials
    "chloroquine":      {"category": "antimalarial",      "brand": ["aralen"]},
    "hydroxychloroquine": {"category": "antimalarial",    "brand": ["plaquenil"]},
    "artemether":       {"category": "antimalarial",      "brand": ["coartem"]},

    # Thyroid
    "levothyroxine":    {"category": "thyroid_hormone",   "brand": ["synthroid", "thyronorm"]},
    "methimazole":      {"category": "antithyroid",       "brand": ["tapazole"]},

    # Others
    "allopurinol":      {"category": "antigout",          "brand": ["zyloprim"]},
    "colchicine":       {"category": "antigout",          "brand": ["colcrys"]},
    "isotretinoin":     {"category": "retinoid",          "brand": ["accutane"]},
    "hydroxyzine":      {"category": "anxiolytic",        "brand": ["vistaril"]},
    "sildenafil":       {"category": "pde5_inhibitor",    "brand": ["viagra"]},
    "tamsulosin":       {"category": "alpha_blocker",     "brand": ["flomax"]},
    "finasteride":      {"category": "5_alpha_reductase", "brand": ["proscar"]},
    "methotrexate":     {"category": "immunosuppressant", "brand": ["trexall"]},
    "cyclosporine":     {"category": "immunosuppressant", "brand": ["neoral"]},
    "azathioprine":     {"category": "immunosuppressant", "brand": ["imuran"]},
}

# ---------------------------------------------------------------------------
# Adverse-Event Dictionary — event: {severity, category, synonyms}
# Severity levels: MILD, MODERATE, SEVERE, CRITICAL
# ---------------------------------------------------------------------------
ADVERSE_EVENTS_DATABASE: dict = {
    # Gastrointestinal
    "nausea":               {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["nauseous", "feeling sick", "queasiness"]},
    "vomiting":             {"severity": "MODERATE",  "category": "gastrointestinal", "synonyms": ["vomited", "emesis", "throwing up"]},
    "diarrhea":             {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["diarrhoea", "loose stools", "loose motions", "watery stools"]},
    "constipation":         {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["difficulty passing stool"]},
    "abdominal pain":       {"severity": "MODERATE", "category": "gastrointestinal", "synonyms": ["stomach pain", "stomach ache", "belly pain", "abdominal cramps", "stomach cramps", "epigastric pain"]},
    "bloating":             {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["abdominal distension", "feeling bloated"]},
    "loss of appetite":     {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["anorexia", "decreased appetite", "poor appetite", "appetite loss"]},
    "dyspepsia":            {"severity": "MILD",     "category": "gastrointestinal", "synonyms": ["indigestion", "upset stomach"]},
    "gi bleeding":          {"severity": "SEVERE",   "category": "gastrointestinal", "synonyms": ["gastrointestinal bleeding", "blood in stool", "melena", "hematemesis"]},
    "pancreatitis":         {"severity": "SEVERE",   "category": "gastrointestinal", "synonyms": ["pancreatic inflammation"]},
    "hepatotoxicity":       {"severity": "CRITICAL", "category": "gastrointestinal", "synonyms": ["liver damage", "liver injury", "liver failure", "hepatic failure"]},

    # Dermatological
    "rash":                 {"severity": "MILD",     "category": "dermatological",   "synonyms": ["skin rash", "eruption", "maculopapular rash", "drug rash"]},
    "itching":              {"severity": "MILD",     "category": "dermatological",   "synonyms": ["pruritus", "itchy skin", "skin itching"]},
    "hives":                {"severity": "MODERATE", "category": "dermatological",   "synonyms": ["urticaria", "welts"]},
    "dry skin":             {"severity": "MILD",     "category": "dermatological",   "synonyms": ["xerosis", "skin dryness"]},
    "photosensitivity":     {"severity": "MILD",     "category": "dermatological",   "synonyms": ["sun sensitivity", "light sensitivity"]},
    "skin peeling":         {"severity": "MODERATE", "category": "dermatological",   "synonyms": ["desquamation", "exfoliation"]},
    "stevens-johnson syndrome": {"severity": "CRITICAL", "category": "dermatological", "synonyms": ["sjs", "toxic epidermal necrolysis", "ten"]},
    "angioedema":           {"severity": "SEVERE",   "category": "dermatological",   "synonyms": ["facial swelling", "lip swelling", "tongue swelling", "face swelling", "swollen face", "swelling of face"]},
    "bruising":             {"severity": "MILD",     "category": "dermatological",   "synonyms": ["ecchymosis", "easy bruising"]},
    "alopecia":             {"severity": "MILD",     "category": "dermatological",   "synonyms": ["hair loss", "hair falling"]},

    # Neurological
    "headache":             {"severity": "MILD",     "category": "neurological",     "synonyms": ["cephalalgia", "head pain", "migraine"]},
    "dizziness":            {"severity": "MILD",     "category": "neurological",     "synonyms": ["lightheadedness", "vertigo", "giddiness", "feeling dizzy"]},
    "drowsiness":           {"severity": "MILD",     "category": "neurological",     "synonyms": ["somnolence", "sleepiness", "lethargy", "feeling sleepy"]},
    "insomnia":             {"severity": "MILD",     "category": "neurological",     "synonyms": ["sleeplessness", "difficulty sleeping", "trouble sleeping"]},
    "tremor":               {"severity": "MODERATE", "category": "neurological",     "synonyms": ["tremors", "shaking", "shaky hands"]},
    "seizure":              {"severity": "SEVERE",   "category": "neurological",     "synonyms": ["seizures", "convulsion", "convulsions", "fits"]},
    "peripheral neuropathy":{"severity": "MODERATE", "category": "neurological",     "synonyms": ["numbness", "tingling", "paresthesia", "pins and needles", "numbness in hands", "numbness in feet"]},
    "confusion":            {"severity": "MODERATE", "category": "neurological",     "synonyms": ["disorientation", "mental confusion", "altered mental status"]},
    "syncope":              {"severity": "SEVERE",   "category": "neurological",     "synonyms": ["fainting", "fainted", "loss of consciousness", "passed out"]},
    "stroke":               {"severity": "CRITICAL", "category": "neurological",     "synonyms": ["cerebrovascular accident", "cva"]},
    "anxiety":              {"severity": "MILD",     "category": "neurological",     "synonyms": ["anxiousness", "nervousness", "feeling anxious"]},
    "depression":           {"severity": "MODERATE", "category": "neurological",     "synonyms": ["depressed mood", "low mood"]},

    # Cardiovascular
    "tachycardia":          {"severity": "MODERATE", "category": "cardiovascular",   "synonyms": ["rapid heart rate", "fast heartbeat", "racing heart", "palpitations"]},
    "bradycardia":          {"severity": "MODERATE", "category": "cardiovascular",   "synonyms": ["slow heart rate"]},
    "hypotension":          {"severity": "MODERATE", "category": "cardiovascular",   "synonyms": ["low blood pressure", "bp drop", "drop in blood pressure"]},
    "hypertension":         {"severity": "MODERATE", "category": "cardiovascular",   "synonyms": ["high blood pressure", "elevated blood pressure", "bp elevated"]},
    "arrhythmia":           {"severity": "SEVERE",   "category": "cardiovascular",   "synonyms": ["irregular heartbeat", "irregular heart rhythm"]},
    "chest pain":           {"severity": "SEVERE",   "category": "cardiovascular",   "synonyms": ["angina", "chest tightness", "chest discomfort"]},
    "heart failure":        {"severity": "CRITICAL", "category": "cardiovascular",   "synonyms": ["cardiac failure", "chf", "congestive heart failure"]},
    "myocardial infarction":{"severity": "CRITICAL", "category": "cardiovascular",   "synonyms": ["heart attack", "mi"]},
    "edema":                {"severity": "MILD",     "category": "cardiovascular",   "synonyms": ["swelling", "peripheral edema", "ankle swelling", "leg swelling", "pedal edema"]},
    "qt prolongation":      {"severity": "SEVERE",   "category": "cardiovascular",   "synonyms": ["long qt"]},

    # Respiratory
    "cough":                {"severity": "MILD",     "category": "respiratory",      "synonyms": ["dry cough", "persistent cough"]},
    "dyspnea":              {"severity": "MODERATE", "category": "respiratory",      "synonyms": ["shortness of breath", "breathlessness", "difficulty breathing", "sob"]},
    "bronchospasm":         {"severity": "SEVERE",   "category": "respiratory",      "synonyms": ["wheezing", "airway constriction"]},
    "respiratory depression":{"severity": "CRITICAL","category": "respiratory",      "synonyms": ["breathing suppression", "respiratory failure"]},

    # Metabolic / Endocrine
    "hypoglycemia":         {"severity": "SEVERE",   "category": "metabolic",        "synonyms": ["low blood sugar", "low sugar", "sugar drop", "blood sugar drop"]},
    "hyperglycemia":        {"severity": "MODERATE", "category": "metabolic",        "synonyms": ["high blood sugar", "elevated blood sugar", "sugar elevated"]},
    "weight gain":          {"severity": "MILD",     "category": "metabolic",        "synonyms": ["increased weight"]},
    "weight loss":          {"severity": "MILD",     "category": "metabolic",        "synonyms": ["decreased weight", "lost weight"]},
    "electrolyte imbalance":{"severity": "MODERATE", "category": "metabolic",        "synonyms": ["hypokalemia", "hyperkalemia", "hyponatremia"]},
    "lactic acidosis":      {"severity": "CRITICAL", "category": "metabolic",        "synonyms": ["metabolic acidosis"]},

    # Renal
    "nephrotoxicity":       {"severity": "SEVERE",   "category": "renal",            "synonyms": ["kidney damage", "renal damage", "kidney injury", "renal failure", "kidney failure"]},
    "urinary retention":    {"severity": "MODERATE", "category": "renal",            "synonyms": ["difficulty urinating"]},
    "proteinuria":          {"severity": "MODERATE", "category": "renal",            "synonyms": ["protein in urine"]},
    "hematuria":            {"severity": "MODERATE", "category": "renal",            "synonyms": ["blood in urine"]},

    # Hematological
    "anemia":               {"severity": "MODERATE", "category": "hematological",    "synonyms": ["low hemoglobin", "low haemoglobin"]},
    "thrombocytopenia":     {"severity": "SEVERE",   "category": "hematological",    "synonyms": ["low platelets", "platelet drop"]},
    "leukopenia":           {"severity": "SEVERE",   "category": "hematological",    "synonyms": ["low white blood cells", "low wbc"]},
    "agranulocytosis":      {"severity": "CRITICAL", "category": "hematological",    "synonyms": ["severe neutropenia"]},
    "bleeding":             {"severity": "MODERATE", "category": "hematological",    "synonyms": ["hemorrhage", "abnormal bleeding", "excessive bleeding"]},

    # Musculoskeletal
    "myalgia":              {"severity": "MILD",     "category": "musculoskeletal",  "synonyms": ["muscle pain", "muscle ache", "body ache"]},
    "arthralgia":           {"severity": "MILD",     "category": "musculoskeletal",  "synonyms": ["joint pain", "joint ache"]},
    "muscle weakness":      {"severity": "MODERATE", "category": "musculoskeletal",  "synonyms": ["weakness", "muscular weakness"]},
    "rhabdomyolysis":       {"severity": "CRITICAL", "category": "musculoskeletal",  "synonyms": ["muscle breakdown"]},
    "tendon rupture":       {"severity": "SEVERE",   "category": "musculoskeletal",  "synonyms": ["achilles rupture", "tendon tear"]},

    # Allergic / Immunological
    "anaphylaxis":          {"severity": "CRITICAL", "category": "allergic",         "synonyms": ["anaphylactic shock", "anaphylactic reaction", "severe allergic reaction"]},
    "allergic reaction":    {"severity": "MODERATE", "category": "allergic",         "synonyms": ["drug allergy", "hypersensitivity", "hypersensitivity reaction"]},
    "drug fever":           {"severity": "MODERATE", "category": "allergic",         "synonyms": ["medication related fever"]},

    # Ocular
    "blurred vision":       {"severity": "MILD",     "category": "ocular",           "synonyms": ["vision changes", "visual disturbance", "blurry vision"]},
    "dry eyes":             {"severity": "MILD",     "category": "ocular",           "synonyms": ["eye dryness"]},

    # ENT
    "tinnitus":             {"severity": "MILD",     "category": "ent",              "synonyms": ["ringing in ears", "ear ringing"]},
    "hearing loss":         {"severity": "MODERATE", "category": "ent",              "synonyms": ["ototoxicity", "decreased hearing"]},

    # General / Systemic
    "fatigue":              {"severity": "MILD",     "category": "general",          "synonyms": ["tiredness", "exhaustion", "feeling tired", "malaise"]},
    "fever":                {"severity": "MILD",     "category": "general",          "synonyms": ["pyrexia", "elevated temperature", "high temperature"]},
    "chills":               {"severity": "MILD",     "category": "general",          "synonyms": ["rigors", "shivering"]},
    "injection site reaction":{"severity": "MILD",   "category": "general",          "synonyms": ["injection site pain", "injection site redness"]},
    "night sweats":         {"severity": "MILD",     "category": "general",          "synonyms": ["nocturnal sweating"]},
    "mouth ulcer":          {"severity": "MILD",     "category": "general",          "synonyms": ["oral ulcer", "stomatitis", "mouth sore"]},
    "dry mouth":            {"severity": "MILD",     "category": "general",          "synonyms": ["xerostomia"]},
}

# ---------------------------------------------------------------------------
# Negation cues — words/phrases that negate a following medical concept
# ---------------------------------------------------------------------------
NEGATION_CUES: list[str] = [
    "no", "not", "none", "never", "neither", "nor", "without",
    "denies", "denied", "deny",
    "absent", "absence of",
    "negative for", "negative",
    "no evidence of", "no sign of", "no signs of",
    "not experiencing", "not complaining of",
    "ruled out", "rules out",
    "unremarkable", "normal",
    "did not develop", "has not developed",
    "no history of", "no complaint of",
    "free of", "free from",
    "resolved", "subsided",
    "does not have", "did not have",
    "no episodes of", "no recurrence",
    "non-reactive", "non reactive",
]

# ---------------------------------------------------------------------------
# Historical / past-context cues — phrases meaning "not a current event"
# ---------------------------------------------------------------------------
HISTORICAL_CUES: list[str] = [
    "last year", "years ago", "months ago", "weeks ago",
    "previously", "prior to", "prior history",
    "history of", "past history of", "past medical history",
    "h/o", "pmh:", "pmh -",
    "childhood", "in childhood", "as a child",
    "long-standing", "longstanding", "chronic",
    "before starting", "before admission",
    "known case of", "known history of",
    "old history", "remote history",
    "pre-existing", "preexisting",
    "previous episode", "earlier episode",
]

# ---------------------------------------------------------------------------
# Temporal-relationship cues — phrases suggesting drug→event timing
# ---------------------------------------------------------------------------
TEMPORAL_CUES: list[str] = [
    "after", "following", "post", "subsequent to",
    "after starting", "after taking", "after receiving",
    "since starting", "since taking", "since receiving",
    "upon taking", "upon starting",
    "within hours", "within days", "within minutes",
    "hours after", "days after", "minutes after",
    "hours later", "days later", "minutes later",
    "shortly after", "soon after", "immediately after",
    "on day", "by day", "after day",
    "one day after", "two days after", "three days after",
    "one week after", "two weeks after",
    "next day", "the following day",
    "during treatment", "while on", "while taking",
    "after the dose", "after dose increase",
    "after initiation", "upon initiation",
    "developed after", "appeared after", "started after",
    "onset after", "new onset",
]

# ---------------------------------------------------------------------------
# Dosage patterns (regex fragments)
# ---------------------------------------------------------------------------
DOSAGE_UNITS: list[str] = [
    "mg", "mcg", "µg", "g", "ml", "cc",
    "units", "iu", "meq",
    "mg/kg", "mg/dl", "mg/ml",
    "tablet", "tablets", "tab", "tabs",
    "capsule", "capsules", "cap", "caps",
    "vial", "vials", "ampoule", "ampule",
    "puff", "puffs", "drops", "drop",
    "patch", "patches",
    "injection", "injections",
    "dose", "doses",
]

# ---------------------------------------------------------------------------
# Severity hierarchy for overall assessment
# ---------------------------------------------------------------------------
SEVERITY_ORDER: dict[str, int] = {
    "MILD": 1,
    "MODERATE": 2,
    "SEVERE": 3,
    "CRITICAL": 4,
}


def build_drug_lookup() -> dict[str, str]:
    """Create a flat lookup: lowercase name/brand → canonical drug name."""
    lookup: dict[str, str] = {}
    for drug, info in DRUG_DATABASE.items():
        lookup[drug] = drug
        for brand in info.get("brand", []):
            lookup[brand.lower()] = drug
    return lookup


def build_adverse_event_lookup() -> dict[str, str]:
    """Create a flat lookup: lowercase synonym → canonical event name."""
    lookup: dict[str, str] = {}
    for event, info in ADVERSE_EVENTS_DATABASE.items():
        lookup[event] = event
        for syn in info.get("synonyms", []):
            lookup[syn.lower()] = event
    return lookup
