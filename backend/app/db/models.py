"""
SQLAlchemy ORM Data Models for UPHSS Platform.
"""

from datetime import datetime, timezone
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    DateTime,
    Text,
    ForeignKey
)
from sqlalchemy.orm import relationship
from backend.app.db.session import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), default="ANALYST", nullable=False) # ADMIN, ANALYST, CLINICIAN, RESEARCHER
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    
    predictions = relationship("Prediction", back_populates="creator")

class SurveillanceRecord(Base):
    __tablename__ = "surveillance_records"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(String(50), index=True, nullable=False)
    area = Column(String(100), index=True, nullable=False)
    disease = Column(String(100), nullable=False)
    hospital_admissions = Column(Integer, nullable=False)
    fever_count = Column(Integer, nullable=False)
    cough_count = Column(Integer, nullable=False)
    wastewater_signal = Column(Float, nullable=False)
    temperature = Column(Float, nullable=False)
    previous_cases = Column(Integer, nullable=False)
    outbreak_flag = Column(Integer, default=0)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Prediction(Base):
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    area = Column(String(100), nullable=False)
    disease = Column(String(100), nullable=False)
    risk_score = Column(Float, nullable=False)
    risk_level = Column(String(50), nullable=False) # LOW, MEDIUM, HIGH, CRITICAL
    top_signals = Column(Text, nullable=True) # JSON or delimiter-separated string
    model_version = Column(String(50), default="outbreak_v1")
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    
    creator = relationship("User", back_populates="predictions")
    alerts = relationship("Alert", back_populates="prediction")

class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    prediction_id = Column(Integer, ForeignKey("predictions.id"), nullable=True)
    area = Column(String(100), nullable=False)
    disease = Column(String(100), nullable=False)
    severity = Column(String(50), nullable=False) # LOW, MEDIUM, HIGH, CRITICAL
    message = Column(Text, nullable=False)
    status = Column(String(50), default="PENDING_REVIEW") # PENDING_REVIEW, ACKNOWLEDGED, RESOLVED, DISMISSED
    reviewer_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    
    prediction = relationship("Prediction", back_populates="alerts")

class ModelRegistryEntry(Base):
    __tablename__ = "model_registry"
    
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(100), nullable=False)
    version = Column(String(50), unique=True, nullable=False)
    algorithm = Column(String(100), nullable=False)
    metrics_json = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String(150), nullable=False)
    action = Column(String(100), nullable=False)
    resource = Column(String(100), nullable=False)
    details = Column(Text, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
