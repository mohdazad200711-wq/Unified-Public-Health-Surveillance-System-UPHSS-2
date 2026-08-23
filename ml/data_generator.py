"""
Synthetic Data Generator for Unified Public Health Surveillance System.
Generates multi-area time-series surveillance datasets with seasonal patterns,
outbreak spikes, wastewater indicators, and environmental correlations.
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_surveillance_data(
    start_date: str = "2025-01-01",
    num_weeks: int = 60,
    areas: list = None,
    disease: str = "Respiratory Infection (ILI)",
    output_path: str = "data/raw/surveillance_data.csv"
):
    if areas is None:
        areas = ["Zone-A (North)", "Zone-B (Central)", "Zone-C (East)", "Zone-D (South)", "Zone-E (West)"]
    np.random.seed(42)
    records = []
    
    start = datetime.strptime(start_date, "%Y-%m-%d")
    
    for area in areas:
        base_admissions = np.random.randint(15, 30)
        base_fever = np.random.randint(20, 35)
        base_cough = np.random.randint(15, 25)
        base_ww = np.random.uniform(8.0, 15.0)
        
        # Determine 1-2 outbreak wave periods for this area
        outbreak_week_start_1 = np.random.randint(15, 22)
        outbreak_duration_1 = np.random.randint(4, 7)
        
        outbreak_week_start_2 = np.random.randint(38, 46)
        outbreak_duration_2 = np.random.randint(5, 8)
        
        prev_cases = base_admissions
        
        for w in range(num_weeks):
            current_date = (start + timedelta(weeks=w)).strftime("%Y-%m-%d")
            
            # Check if this week is in outbreak period
            is_outbreak = (
                (outbreak_week_start_1 <= w < outbreak_week_start_1 + outbreak_duration_1) or
                (outbreak_week_start_2 <= w < outbreak_week_start_2 + outbreak_duration_2)
            )
            
            # Multiplier during outbreaks
            mult = np.random.uniform(2.2, 3.8) if is_outbreak else np.random.uniform(0.85, 1.2)
            
            # Seasonal temperature fluctuation
            temp = 22.0 + 8.0 * np.sin(2 * np.pi * w / 52) + np.random.normal(0, 1.5)
            
            # Synthetic indicators
            hospital_admissions = int(max(5, base_admissions * mult + np.random.normal(0, 3)))
            fever_count = int(max(5, base_fever * mult * 1.2 + np.random.normal(0, 4)))
            cough_count = int(max(5, base_cough * mult * 1.1 + np.random.normal(0, 3)))
            
            # Wastewater signal often spikes 1 week earlier
            ww_mult = mult * (1.3 if is_outbreak else 1.0)
            wastewater_signal = round(float(max(2.0, base_ww * ww_mult + np.random.normal(0, 2))), 2)
            
            # --- Realistic outbreak labeling with noise ---
            # Transition periods (1-2 weeks before/after outbreak) are ambiguous
            is_transition = (
                (outbreak_week_start_1 - 1 <= w < outbreak_week_start_1) or
                (outbreak_week_start_1 + outbreak_duration_1 <= w < outbreak_week_start_1 + outbreak_duration_1 + 1) or
                (outbreak_week_start_2 - 1 <= w < outbreak_week_start_2) or
                (outbreak_week_start_2 + outbreak_duration_2 <= w < outbreak_week_start_2 + outbreak_duration_2 + 1)
            )
            
            if is_outbreak:
                # 92% correctly labeled as outbreak, 8% noise
                outbreak_label = 0 if np.random.random() < 0.08 else 1
            elif is_transition:
                # Transition periods: 55% labeled as outbreak (ambiguous early signals)
                outbreak_label = 1 if np.random.random() < 0.55 else 0
            else:
                # Normal period: clean labels
                outbreak_label = 0
            
            records.append({
                "date": current_date,
                "area": area,
                "disease": disease,
                "hospital_admissions": hospital_admissions,
                "fever_count": fever_count,
                "cough_count": cough_count,
                "wastewater_signal": wastewater_signal,
                "temperature": round(temp, 1),
                "previous_cases": prev_cases,
                "outbreak": outbreak_label
            })
            
            prev_cases = hospital_admissions

    df = pd.DataFrame(records)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[OK] Generated {len(df)} surveillance records -> {output_path}")
    return df

def generate_adverse_event_samples(output_path: str = "data/raw/adverse_events_sample.json"):
    import json
    samples = [
        {
            "id": "AE-101",
            "report_date": "2026-02-10",
            "source": "De-identified Clinic Note",
            "text": "Patient was administered Azithromycin 500mg. Within 4 hours developed acute urticaria, facial swelling, and severe dizziness.",
            "known_drug": "Azithromycin",
            "suspected_events": ["urticaria", "facial swelling", "dizziness"],
            "severity": "HIGH"
        },
        {
            "id": "AE-102",
            "report_date": "2026-02-12",
            "source": "Pharmacovigilance Survey",
            "text": "Patient on Amoxicillin reported mild gastrointestinal upset, nausea and headache for 2 days. Symptoms resolved upon completion.",
            "known_drug": "Amoxicillin",
            "suspected_events": ["nausea", "headache", "gastrointestinal upset"],
            "severity": "LOW"
        },
        {
            "id": "AE-103",
            "report_date": "2026-02-14",
            "source": "Hospital Inpatient Form",
            "text": "Following Metformin dosage increase, patient experienced lactic acidosis, acute shortness of breath and lethargy.",
            "known_drug": "Metformin",
            "suspected_events": ["lactic acidosis", "shortness of breath", "lethargy"],
            "severity": "CRITICAL"
        },
        {
            "id": "AE-104",
            "report_date": "2026-02-15",
            "source": "De-identified Clinic Note",
            "text": "Patient taking Lisinopril presented with a persistent dry cough and throat irritation lasting over 3 weeks.",
            "known_drug": "Lisinopril",
            "suspected_events": ["persistent dry cough", "throat irritation"],
            "severity": "MEDIUM"
        },
        {
            "id": "AE-105",
            "report_date": "2026-02-18",
            "source": "Post-Market Voluntary Report",
            "text": "Patient on Atorvastatin experienced severe bilateral muscle aches, myalgia and generalized fatigue.",
            "known_drug": "Atorvastatin",
            "suspected_events": ["muscle aches", "myalgia", "fatigue"],
            "severity": "MEDIUM"
        }
    ]
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(samples, f, indent=2)
    print(f"[OK] Generated {len(samples)} sample adverse event records -> {output_path}")

if __name__ == "__main__":
    generate_surveillance_data()
