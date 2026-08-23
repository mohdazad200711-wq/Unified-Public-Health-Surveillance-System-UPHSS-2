"""
Data Preprocessing and Feature Engineering for Outbreak Prediction Model.
Implements data validation, time-aware feature calculation, and chronological train/test split.
"""

import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any

FEATURE_COLUMNS = [
    "hospital_admissions",
    "fever_count",
    "cough_count",
    "wastewater_signal",
    "temperature",
    "previous_cases",
    "admissions_growth_rate",
    "symptom_total",
    "symptom_to_admission_ratio",
    "fever_cough_ratio",
    "wastewater_to_admission_ratio"
]

TARGET_COLUMN = "outbreak"

def validate_and_clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate data integrity and remove invalid records."""
    df = df.copy()
    
    # Sort chronologically by date and area
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["area", "date"]).reset_index(drop=True)
    
    # Check nulls
    df = df.dropna(subset=["hospital_admissions", "fever_count", "cough_count", "wastewater_signal", "outbreak"])
    
    # Non-negative constraints
    numeric_cols = ["hospital_admissions", "fever_count", "cough_count", "wastewater_signal", "previous_cases"]
    for col in numeric_cols:
        df[col] = df[col].clip(lower=0)
        
    return df

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """Engineer time-series velocity and ratio features."""
    df = validate_and_clean_data(df)
    
    # Growth rate vs previous period
    prev = df["previous_cases"].replace(0, 1)
    df["admissions_growth_rate"] = ((df["hospital_admissions"] - df["previous_cases"]) / prev).clip(-2.0, 5.0)
    
    # Symptom aggregates
    df["symptom_total"] = df["fever_count"] + df["cough_count"]
    
    # Ratios
    adm = df["hospital_admissions"].replace(0, 1)
    df["symptom_to_admission_ratio"] = (df["symptom_total"] / adm).clip(0.0, 10.0)
    
    cough = df["cough_count"].replace(0, 1)
    df["fever_cough_ratio"] = (df["fever_count"] / cough).clip(0.0, 5.0)
    
    df["wastewater_to_admission_ratio"] = (df["wastewater_signal"] / adm).clip(0.0, 5.0)
    
    return df

def chronological_split(df: pd.DataFrame, train_ratio: float = 0.8) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Split data strictly by time to avoid future lookahead data leakage."""
    dates = sorted(df["date"].unique())
    split_idx = int(len(dates) * train_ratio)
    split_date = dates[split_idx]
    
    train_df = df[df["date"] < split_date].copy()
    test_df = df[df["date"] >= split_date].copy()
    
    print(f"Chronological split at date {split_date.strftime('%Y-%m-%d')}:")
    print(f"  Train samples: {len(train_df)} | Test samples: {len(test_df)}")
    return train_df, test_df
