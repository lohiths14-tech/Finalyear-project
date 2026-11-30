"""
ORM model — persists every scan result to SQLite.
"""

from datetime import UTC, datetime
import uuid

from sqlalchemy import Column, DateTime, Float, Index, String, Text

from .database import Base


class ScanResult(Base):
    __tablename__ = "scans"
    __table_args__ = (
        Index("ix_scans_scan_type_timestamp", "scan_type", "timestamp"),
    )

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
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

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
