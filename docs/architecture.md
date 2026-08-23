# Unified Public Health Surveillance System (UPHSS)
## AI-Assisted Outbreak Prediction, Medical Image Screening & Pharmacovigilance

### System Architecture Diagram

```mermaid
graph TD
    subgraph Data_Layer [Data Ingestion & Surveillance Sources]
        D1[Hospital Admissions & ER Trends]
        D2[Symptom Logs - Fever, Cough]
        D3[Wastewater Viral Load Indicators]
        D4[Environmental & Weather Metrics]
        D5[Chest X-Ray Radiographs]
        D6[De-identified Clinical / Patient Reports]
    end

    subgraph Preprocessing_Layer [Validation & Feature Engineering]
        P1[Pandas Data Quality & Range Validation]
        P2[Time-Series Lag & Growth Velocity Calculation]
        P3[Image Normalization & CLAHE Enhancement]
        P4[Clinical NLP Tokenization & Entity Extraction]
    end

    subgraph AI_ML_Engines [AI / ML Analytical Services]
        M1[Module A: Outbreak Risk Predictor<br/>Random Forest / Logistic Regression<br/>Time-Aware Early Warning]
        M2[Module B: Chest X-Ray Screening AI<br/>Transfer Learning CNN<br/>Normal / Pneumonia / TB]
        M3[Module C: Pharmacovigilance NLP<br/>Drug & Adverse Reaction Signal Extractor]
    end

    subgraph Governance_Layer [Risk, Alert & Governance Engine]
        R1[Multi-Tier Risk Decision Engine<br/>LOW / MEDIUM / HIGH / CRITICAL]
        R2[Dynamic Threshold & Alert Generator]
        R3[Explainability Layer - Feature Impact Weights]
        R4[Human-in-the-Loop Review Queue]
    end

    subgraph Backend_Layer [FastAPI REST Backend]
        B1[JWT Auth & RBAC Security]
        B2[RESTful Endpoints /outbreak, /imaging, /nlp]
        B3[SQLAlchemy ORM + SQLite/PostgreSQL]
        B4[Model Registry & System Audit Logger]
    end

    subgraph Frontend_Layer [Modern React + Tailwind Dashboard]
        F1[Interactive Geospatial Outbreak Map - Leaflet]
        F2[Multi-Metric Time-Series Analytics - Recharts]
        F3[X-Ray Diagnostic Screening Studio]
        F4[Adverse Event Signal Explorer]
        F5[Alerts & Review Action Station]
    end

    %% Flow connections
    D1 --> P1
    D2 --> P1
    D3 --> P1
    D4 --> P1
    D5 --> P3
    D6 --> P4

    P1 --> P2 --> M1
    P3 --> M2
    P4 --> M3

    M1 --> R1
    M2 --> R1
    M3 --> R1

    R1 --> R2 --> B2
    R1 --> R3 --> B2
    R1 --> R4 --> B2

    B1 --- B2
    B2 --- B3
    B2 --- B4

    B2 <==> Frontend_Layer
    Frontend_Layer --> F1
    Frontend_Layer --> F2
    Frontend_Layer --> F3
    Frontend_Layer --> F4
    Frontend_Layer --> F5
```

---

## Component Breakdown

### 1. Ingestion & Quality Layer
- Validates data completeness, prevents duplicates, checks date sequencing, and eliminates data leakage by enforcing strict chronological time splits.
- Performs feature engineering: 7-day rolling admission counts, week-over-week velocity, symptom surge rates, and multi-signal convergence scores.

### 2. Module A — Outbreak Prediction & Early Warning
- Predicts area-level outbreak risk probability for respiratory and infectious diseases.
- Outputs confidence scores, risk categories, and top contributing factors (e.g. *"Admissions +54%, Fever trend +42%"*).

### 3. Module B — Medical Image Screening
- Computer Vision model (MobileNetV2/ResNet architecture) for rapid triaging of chest X-rays into:
  - `Normal`
  - `Suspected Pneumonia`
  - `Suspected Tuberculosis (TB)`
- Returns calibrated probability distributions with explicit uncertainty indicators, prompting clinical specialist review.

### 4. Module C — Drug Adverse-Event Detection (NLP)
- Analyzes de-identified clinical notes and post-market medication feedback.
- Identifies mentioned drugs, co-occurring adverse reactions, and alerts researchers to anomalous reaction spikes.

### 5. Backend & Data Persistence Layer
- **Framework**: Python 3.10+ with FastAPI for high-performance async REST APIs.
- **Database**: Relational SQL (SQLite / PostgreSQL) tracking surveillance metrics, model predictions, alert lifecycle, and security audit logs.
- **Security**: Password hashing (bcrypt), JSON Web Tokens (JWT), Role-Based Access Control (`Admin`, `Health Analyst`, `Clinician`, `Researcher`).

### 6. Frontend Dashboard Experience
- Built with React + Tailwind CSS + Lucide Icons + Leaflet (Geospatial) + Recharts (Time-series).
- Designed with rich dark/light UI, glassmorphic cards, intuitive navigation, and direct human-in-the-loop action buttons (Acknowledge / Escalate / Dismiss alerts).
