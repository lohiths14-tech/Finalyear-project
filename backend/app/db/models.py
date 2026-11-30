"""
ORM model — persists every scan result to SQLite.
"""

from datetime import UTC, datetime
import uuid
from typing import Optional

from sqlalchemy import Column, DateTime, Float, Index, String, Text, Boolean
from sqlalchemy.dialects.postgresql import JSONB

from .database import Base


class ScanResult(Base):
    __tablename__ = "scans"
    __table_args__ = (
        Index("ix_scans_scan_type_timestamp", "scan_type", "timestamp"),
        Index("ix_scans_scan_type_timestamp_user", "scan_type", "timestamp", "user_id"),
        Index("ix_scans_disease_type_timestamp", "disease_type", "timestamp"),
        Index("ix_scans_plot_id_timestamp", "plot_id", "timestamp"),
        Index("ix_scans_user_id_timestamp", "user_id", "timestamp"),
        Index("ix_scans_deleted_at", "deleted_at"),
    )

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, nullable=True, index=True)  # User association for multi-user support
    scan_type = Column(String, nullable=False, index=True)  # 'field' | 'leaf' - indexed for filtering
    plot_id = Column(String, nullable=True, index=True)  # optional user-supplied plot/field ID for multi-day progression
    filename = Column(String, nullable=False)
    disease_type = Column(String, nullable=False, index=True)  # indexed for disease-specific queries
    severity = Column(Float, nullable=False)
    confidence = Column(Float, nullable=False)
    spread_risk = Column(String, nullable=True)  # field-only
    treatment = Column(String, nullable=False)
    timestamp = Column(DateTime, default=lambda: datetime.now(UTC), index=True)  # indexed for ORDER BY DESC
    full_results = Column(Text, nullable=False)  # JSON blob
    deleted_at = Column(DateTime, nullable=True, default=None)  # soft deletes for audit trail


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=True)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(UTC))
    updated_at = Column(DateTime, default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC))
    last_login = Column(DateTime, nullable=True)
