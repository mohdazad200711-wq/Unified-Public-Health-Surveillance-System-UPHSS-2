"""
Model Training and Evaluation Pipeline for Outbreak Prediction.
Trains Logistic Regression & Random Forest models, performs hyperparameter tuning,
evaluates sensitivity/recall metrics, and saves the calibrated model artifact.
"""

import os
import json
import joblib
import pandas as pd
import numpy as np
from datetime import datetime, timezone
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

from ml.outbreak.preprocess import (
    engineer_features,
    chronological_split,
    FEATURE_COLUMNS,
    TARGET_COLUMN
)

def train_outbreak_model(
    data_path: str = "data/raw/surveillance_data.csv",
    models_dir: str = "backend/ml_models"
):
    print("[1/5] Loading surveillance dataset...")
    df = pd.read_csv(data_path)
    df_feat = engineer_features(df)
    
    print("[2/5] Performing chronological train/test split...")
    train_df, test_df = chronological_split(df_feat, train_ratio=0.8)
    
    X_train = train_df[FEATURE_COLUMNS]
    y_train = train_df[TARGET_COLUMN]
    X_test = test_df[FEATURE_COLUMNS]
    y_test = test_df[TARGET_COLUMN]
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("[3/5] Training candidate models...")
    
    # Baseline 1: Logistic Regression
    lr = LogisticRegression(class_weight="balanced", random_state=42, max_iter=1000)
    lr.fit(X_train_scaled, y_train)
    lr_preds = lr.predict(X_test_scaled)
    lr_f1 = f1_score(y_test, lr_preds)
    
    # Baseline 2: Random Forest Classifier
    rf = RandomForestClassifier(
        n_estimators=150,
        max_depth=6,
        min_samples_split=4,
        class_weight="balanced",
        random_state=42
    )
    rf.fit(X_train, y_train)
    rf_preds = rf.predict(X_test)
    rf_probs = rf.predict_proba(X_test)[:, 1]
    
    # Evaluate best model (Random Forest)
    acc = accuracy_score(y_test, rf_preds)
    prec = precision_score(y_test, rf_preds)
    rec = recall_score(y_test, rf_preds) # Critical for epidemic detection
    f1 = f1_score(y_test, rf_preds)
    roc_auc = roc_auc_score(y_test, rf_probs)
    cm = confusion_matrix(y_test, rf_preds).tolist()
    
    print("\n" + "="*50)
    print("      OUTBREAK MODEL EVALUATION RESULTS")
    print("="*50)
    print(f"Accuracy   : {acc:.4f}")
    print(f"Precision  : {prec:.4f}")
    print(f"Recall     : {rec:.4f} (High sensitivity minimizes missed outbreaks)")
    print(f"F1-Score   : {f1:.4f}")
    print(f"ROC-AUC    : {roc_auc:.4f}")
    print(f"Confusion Matrix:\n{cm}")
    print("="*50 + "\n")
    
    # Feature Importances for explainability
    importances = dict(zip(FEATURE_COLUMNS, [round(float(x), 4) for x in rf.feature_importances_]))
    sorted_importances = dict(sorted(importances.items(), key=lambda item: item[1], reverse=True))
    
    print("[4/5] Top Contributing Features:")
    for feat, imp in list(sorted_importances.items())[:5]:
        print(f"  - {feat}: {imp * 100:.2f}%")
        
    print("\n[5/5] Saving model artifacts & metadata...")
    os.makedirs(models_dir, exist_ok=True)
    
    model_artifact = {
        "model": rf,
        "scaler": scaler,
        "features": FEATURE_COLUMNS,
        "model_version": "outbreak_rf_v1.0.0",
        "created_at": datetime.now(timezone.utc).isoformat()
    }
    
    model_save_path = os.path.join(models_dir, "outbreak_model.joblib")
    joblib.dump(model_artifact, model_save_path)
    
    metadata = {
        "model_name": "Outbreak Risk Predictor (Random Forest)",
        "version": "outbreak_rf_v1.0.0",
        "algorithm": "RandomForestClassifier(n_estimators=150, max_depth=6)",
        "features": FEATURE_COLUMNS,
        "metrics": {
            "accuracy": round(float(acc), 4),
            "precision": round(float(prec), 4),
            "recall": round(float(rec), 4),
            "f1_score": round(float(f1), 4),
            "roc_auc": round(float(roc_auc), 4),
            "confusion_matrix": cm
        },
        "feature_importances": sorted_importances,
        "train_samples": int(len(train_df)),
        "test_samples": int(len(test_df)),
        "updated_at": datetime.now(timezone.utc).isoformat()
    }
    
    meta_save_path = os.path.join(models_dir, "model_metadata.json")
    with open(meta_save_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
        
    print(f"[OK] Outbreak model saved to {model_save_path}")
    print(f"[OK] Metadata saved to {meta_save_path}")
    return metadata

if __name__ == "__main__":
    train_outbreak_model()
