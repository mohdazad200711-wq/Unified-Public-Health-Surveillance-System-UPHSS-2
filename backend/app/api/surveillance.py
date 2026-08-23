"""
Surveillance Data Management and Trend Analytics API.
"""

from fastapi import APIRouter, Depends, Query, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import pandas as pd
import io
from backend.app.db.session import get_db
from backend.app.db.models import SurveillanceRecord, AuditLog, User
from backend.app.api.auth import get_current_user, require_roles
from backend.app.schemas.surveillance import SurveillanceRecordCreate, SurveillanceRecordResponse

router = APIRouter(prefix="/surveillance", tags=["Surveillance Data"])

@router.get("/records", response_model=List[SurveillanceRecordResponse])
def get_surveillance_records(
    area: Optional[str] = None,
    limit: int = Query(100, le=500),
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    query = db.query(SurveillanceRecord)
    if area and area != "All":
        query = query.filter(SurveillanceRecord.area == area)
    return query.order_by(SurveillanceRecord.date.asc()).limit(limit).all()

@router.get("/trends")
def get_surveillance_trends(
    area: Optional[str] = None,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
):
    query = db.query(SurveillanceRecord)
    if area and area != "All":
        query = query.filter(SurveillanceRecord.area == area)
        
    records = query.order_by(SurveillanceRecord.date.asc()).all()
    
    # If DB is empty, load from raw CSV directly for instant visual data
    if not records:
        try:
            df = pd.read_csv("data/raw/surveillance_data.csv")
            if area and area != "All":
                df = df[df["area"] == area]
            records_data = df.to_dict(orient="records")
            return {
                "total_points": len(records_data),
                "data": records_data
            }
        except Exception:
            return {"total_points": 0, "data": []}
            
    trends_data = [
        {
            "id": r.id,
            "date": r.date,
            "area": r.area,
            "disease": r.disease,
            "hospital_admissions": r.hospital_admissions,
            "fever_count": r.fever_count,
            "cough_count": r.cough_count,
            "wastewater_signal": r.wastewater_signal,
            "temperature": r.temperature,
            "previous_cases": r.previous_cases,
            "outbreak_flag": r.outbreak_flag
        }
        for r in records
    ]
    return {
        "total_points": len(trends_data),
        "data": trends_data
    }

@router.post("/import-csv")
async def import_surveillance_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("ADMIN", "ANALYST")),
):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only .csv files are supported")

    try:
        content = await file.read()
        if not content:
            raise ValueError("The CSV file is empty.")
        df = pd.read_csv(io.BytesIO(content))
    except (UnicodeDecodeError, pd.errors.ParserError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=f"Invalid CSV file: {exc}") from exc
    
    required_cols = ["date", "area", "disease", "hospital_admissions", "fever_count", "cough_count", "wastewater_signal"]
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise HTTPException(status_code=400, detail=f"CSV missing mandatory columns: {missing}")

    if df.empty:
        raise HTTPException(status_code=422, detail="The CSV has no data rows.")
    if len(df) > 10_000:
        raise HTTPException(status_code=413, detail="CSV exceeds the 10,000-row import limit.")

    numeric_columns = ["hospital_admissions", "fever_count", "cough_count", "wastewater_signal"]
    optional_numeric = {"temperature": 22.0, "previous_cases": 0, "outbreak": 0}
    try:
        df["date"] = pd.to_datetime(df["date"], errors="raise").dt.strftime("%Y-%m-%d")
        for column in numeric_columns:
            df[column] = pd.to_numeric(df[column], errors="raise")
        for column, default in optional_numeric.items():
            if column not in df.columns:
                df[column] = default
            df[column] = pd.to_numeric(df[column], errors="raise").fillna(default)
    except (TypeError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=f"Invalid date or numeric value in CSV: {exc}") from exc

    if df[numeric_columns].isna().any().any():
        raise HTTPException(status_code=422, detail="Required numeric columns cannot be blank.")

    if (df[numeric_columns + ["previous_cases"]] < 0).any().any():
        raise HTTPException(status_code=422, detail="Counts and wastewater values must be non-negative.")

    existing_keys = set(
        db.query(SurveillanceRecord.date, SurveillanceRecord.area, SurveillanceRecord.disease).all()
    )
    seen_keys = set()
    imported_count = 0
    skipped_duplicates = 0
    for _, row in df.iterrows():
        key = (str(row["date"]), str(row["area"]), str(row["disease"]))
        if key in existing_keys or key in seen_keys:
            skipped_duplicates += 1
            continue
        seen_keys.add(key)
        rec = SurveillanceRecord(
            date=str(row["date"]),
            area=str(row["area"]),
            disease=str(row.get("disease", "Respiratory Infection")),
            hospital_admissions=int(row["hospital_admissions"]),
            fever_count=int(row["fever_count"]),
            cough_count=int(row["cough_count"]),
            wastewater_signal=float(row["wastewater_signal"]),
            temperature=float(row.get("temperature", 22.0)),
            previous_cases=int(row.get("previous_cases", 0)),
            outbreak_flag=int(row.get("outbreak", 0))
        )
        db.add(rec)
        imported_count += 1
        
    db.commit()
    
    # Audit log
    audit = AuditLog(
        user_email=current_user.email,
        action="IMPORT_CSV",
        resource="SURVEILLANCE_DATA",
        details=(
            f"Imported {imported_count} records from file {file.filename}; "
            f"skipped {skipped_duplicates} duplicate rows"
        )
    )
    db.add(audit)
    db.commit()
    
    return {
        "message": f"Successfully ingested {imported_count} surveillance records",
        "count": imported_count,
        "skipped_duplicates": skipped_duplicates,
    }
