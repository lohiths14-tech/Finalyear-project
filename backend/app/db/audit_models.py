"""
Audit logging models for tracking sensitive operations.
"""

from datetime import datetime, timezone
from typing import Optional
import uuid

from sqlalchemy import Column, String, DateTime, Text, Index
from sqlalchemy.dialects.sqlite import TEXT

from .database import Base


class AuditLog(Base):
    """
    Comprehensive audit log for security-sensitive operations.
    Supports multi-tenant environments with user_id tracking.
    """
    
    __tablename__ = "audit_logs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc), index=True)
    
    # User context
    user_id = Column(String, nullable=True, index=True)
    username = Column(String, nullable=True)  # Snapshot at time of action
    
    # Action details
    action = Column(String, nullable=False, index=True)  # e.g., "scan.created", "user.login", "scan.deleted"
    
    # Resource context
    resource_type = Column(String, nullable=True)  # e.g., "Scan", "User", "Model"
    resource_id = Column(String, nullable=True, index=True)
    
    # Request context
    ip_address = Column(String, nullable=True)
    user_agent = Column(String, nullable=True)
    request_id = Column(String, nullable=True, index=True)  # Correlate with request logs
    
    # Change details (for updates)
    old_value = Column(Text, nullable=True)  # SQLite TEXT for JSON
    new_value = Column(Text, nullable=True)  # SQLite TEXT for JSON
    
    # Metadata
    severity = Column(String, nullable=True, default="info")  # info, warning, error, critical
    message = Column(Text, nullable=True)
    
    __table_args__ = (
        Index("ix_audit_logs_timestamp_user", "timestamp", "user_id"),
        Index("ix_audit_logs_resource", "resource_type", "resource_id"),
        Index("ix_audit_logs_action_timestamp", "action", "timestamp"),
    )
    
    def __repr__(self):
        return f"<AuditLog {self.action} by {self.user_id} at {self.timestamp}>"