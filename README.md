# Unified Public Health Surveillance System (UPHSS)

> **AI-Assisted Disease Outbreak Prediction, Medical Image Screening & Pharmacovigilance**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18+-61DAFB.svg)](https://reactjs.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 Project Overview
The **Unified Public Health Surveillance System (UPHSS)** is a decision-support platform that unifies multi-source epidemiological data with documented integration slots for approved medical computer-vision and clinical-NLP models.

### 🌟 Core Capabilities
1. **Module A — Outbreak Prediction & Early Warning**: Machine Learning model forecasting outbreak probability using hospital admissions, fever/cough velocity, wastewater viral load, and climate indicators.
2. **Module B — Chest X-Ray Integration Slot**: Reserved for an approved external X-ray model. Screening is currently disabled while the replacement model is integrated and validated.
3. **Module C — Pharmacovigilance NLP Integration Slot**: Reserved for an approved external NLP model. Text analysis is currently disabled while the replacement model is integrated and validated.
4. **Interactive Dashboard**: Real-time geospatial risk mapping (Leaflet), time-series analytics (Recharts), and human-in-the-loop review station.
5. **Robust Governance**: JWT-based Role-Based Access Control (`Admin`, `Analyst`, `Clinician`, `Researcher`), Model Registry, and comprehensive audit logs.

---

## 🏗️ Project Structure
```text
├── backend/                  # FastAPI REST API & Database
│   ├── app/
│   │   ├── api/              # Route handlers (/outbreak, /imaging, /nlp, etc.)
│   │   ├── core/             # Security, JWT, configuration
│   │   ├── db/               # SQLAlchemy models & sessions
│   │   ├── schemas/          # Pydantic validation schemas
│   │   └── services/         # Business & inference logic
│   └── requirements.txt
├── ml/                       # Machine Learning, Computer Vision & NLP models
│   ├── outbreak/             # Time-aware outbreak prediction training & inference
│   ├── imaging/              # X-ray integration adapter (currently disabled)
│   ├── nlp/                  # NLP integration adapter (currently disabled)
│   └── data_generator.py     # Realistic multi-signal dataset synthesizer
├── frontend/                 # Vite + React + Tailwind CSS Dashboard
│   ├── src/
│   │   ├── components/       # Reusable UI cards, maps, charts, badges
│   │   ├── pages/            # Dashboard, Outbreak, X-Ray, Adverse Events, Alerts
│   │   ├── context/          # Global Auth & State Context
│   │   └── services/         # Axios API Client
│   └── package.json
├── data/                     # Raw, processed, and sample surveillance data
├── tests/                    # Unit, integration, and ML validation test suite
└── docs/                     # Architecture, Model Cards, API Specs, and User Guides
```

---

## 🛡️ Responsible AI & Ethical Principle
This system is an **AI-assisted decision-support prototype** designed to prioritize surveillance alerts and assist healthcare workers. It is **not** an autonomous diagnostic device. All high-risk alerts require human verification.

## Run the demo locally

1. Create and activate a Python 3.10+ virtual environment, then install the backend dependencies:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r backend\requirements.txt
   ```

2. Copy `.env.example` to `.env` and replace `SECRET_KEY` before any shared deployment.

3. Start the API from the project root:

   ```powershell
   python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
   ```

4. In a second terminal, start the dashboard:

   ```powershell
   cd frontend
   npm install
   npm run dev
   ```

Open `http://127.0.0.1:3000`. The local demo account is `admin@uphss.gov` with password `admin123`; change both values in `.env` before sharing the app.

## Validation

```powershell
.\venv\Scripts\python.exe -m pytest -q
cd frontend; npm run build
```

## Prototype data and safety

- Surveillance records included in this repository are **synthetic demo data**. The legacy synthetic X-ray and NLP implementations are archived and are not part of the active runtime.
- The X-ray and NLP modules are intentionally disabled until incoming friend models are integrated and validated; they never substitute heuristic output for clinical screening or text analysis.
- Displayed model status distinguishes demo validation from clinical deployment. Do not use this prototype for diagnosis, treatment, or real patient records.
