"""
Audit Logging - Comprehensive audit trail for security-sensitive operations.

This module provides:
- AuditLog model for database persistence
- Audit logger for FastAPI middleware
- Helper functions for recording events
"""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.audit_models import AuditLog
from ..db.database import utc_timestamp

# ─────────────────────────────────────────────────────────────────────────────
# Audit Event Recording
# ─────────────────────────────────────────────────────────────────────────────


async def record_audit_event(
    session: AsyncSession,
    action: str,
    user_id: str | None = None,
    username: str | None = None,
    resource_type: str | None = None,
    resource_id: str | None = None,
    ip_address: str | None = None,
    user_agent: str | None = None,
    request_id: str | None = None,
    old_value: dict | None = None,
    new_value: dict | None = None,
    severity: str = "info",
    message: str | None = None,
) -> AuditLog:
    """
    Record an audit log entry.

    Args:
        session: Database session
        action: Action performed (e.g., "scan.created", "user.login")
        user_id: User ID
        username: Username (snapshot)
        resource_type: Type of resource affected
        resource_id: Resource ID
        ip_address: Client IP address
        user_agent: Client user agent
        request_id: Request correlation ID
        old_value: Previous value (for updates)
        new_value: New value (for updates)
        severity: Event severity (info, warning, error, critical)
        message: Optional human-readable message

    Returns:
        Created AuditLog instance
    """
    log_entry = AuditLog(
        action=action,
        user_id=user_id,
        username=username,
        resource_type=resource_type,
        resource_id=resource_id,
        ip_address=ip_address,
        user_agent=user_agent,
        request_id=request_id,
        old_value=old_value,
        new_value=new_value,
        severity=severity,
        message=message,
    )

    session.add(log_entry)
    await session.commit()
    await session.refresh(log_entry)

    return log_entry


# ─────────────────────────────────────────────────────────────────────────────
# Audit Event Types
# ─────────────────────────────────────────────────────────────────────────────


async def log_scan_created(
    session: AsyncSession,
    scan_id: str,
    scan_type: str,
    user_id: str | None = None,
    filename: str = "",
) -> AuditLog:
    """Log scan creation event."""
    return await record_audit_event(
        session=session,
        action="scan.created",
        user_id=user_id,
        resource_type="Scan",
        resource_id=scan_id,
        new_value={"scan_type": scan_type, "filename": filename},
        severity="info",
        message=f"New {scan_type} scan created",
    )


async def log_scan_updated(
    session: AsyncSession,
    scan_id: str,
    user_id: str | None = None,
    old_status: str = "",
    new_status: str = "",
) -> AuditLog:
    """Log scan status update."""
    return await record_audit_event(
        session=session,
        action="scan.updated",
        user_id=user_id,
        resource_type="Scan",
        resource_id=scan_id,
        old_value={"status": old_status},
        new_value={"status": new_status},
        severity="info",
        message=f"Scan status updated: {old_status} -> {new_status}",
    )


async def log_scan_deleted(
    session: AsyncSession,
    scan_id: str,
    user_id: str | None = None,
    filename: str = "",
) -> AuditLog:
    """Log scan deletion (soft delete)."""
    return await record_audit_event(
        session=session,
        action="scan.deleted",
        user_id=user_id,
        resource_type="Scan",
        resource_id=scan_id,
        old_value={"filename": filename},
        severity="warning",
        message=f"Scan deleted (soft delete): {filename}",
    )


async def log_user_login(
    session: AsyncSession,
    user_id: str,
    username: str,
    ip_address: str | None = None,
    success: bool = True,
) -> AuditLog:
    """Log user login attempt."""
    return await record_audit_event(
        session=session,
        action="user.login",
        user_id=user_id,
        username=username,
        ip_address=ip_address,
        severity="info" if success else "warning",
        message=f"User login {'successful' if success else 'failed'}",
    )


async def log_user_registration(
    session: AsyncSession,
    user_id: str,
    username: str,
    ip_address: str | None = None,
) -> AuditLog:
    """Log user registration."""
    return await record_audit_event(
        session=session,
        action="user.registered",
        user_id=user_id,
        username=username,
        ip_address=ip_address,
        severity="info",
        message=f"New user registered: {username}",
    )


async def log_model_update(
    session: AsyncSession,
    model_id: str,
    model_name: str,
    user_id: str | None = None,
    old_version: str = "",
    new_version: str = "",
) -> AuditLog:
    """Log model update event."""
    return await record_audit_event(
        session=session,
        action="model.updated",
        user_id=user_id,
        resource_type="Model",
        resource_id=model_id,
        old_value={"version": old_version},
        new_value={"version": new_version},
        severity="info",
        message=f"Model updated: {model_name} {old_version} -> {new_version}",
    )


# ─────────────────────────────────────────────────────────────────────────────
# Audit Query Helpers
# ─────────────────────────────────────────────────────────────────────────────


async def get_user_audit_logs(
    session: AsyncSession,
    user_id: str,
    limit: int = 50,
    offset: int = 0,
) -> list[AuditLog]:
    """Get audit logs for a specific user."""
    stmt = (
        select(AuditLog)
        .where(AuditLog.user_id == user_id)
        .order_by(AuditLog.timestamp.desc())
        .limit(limit)
        .offset(offset)
    )
    result = await session.execute(stmt)
    return result.scalars().all()


async def get_audit_logs_by_action(
    session: AsyncSession,
    action: str,
    days: int = 7,
) -> list[AuditLog]:
    """Get audit logs for a specific action type."""
    from datetime import timedelta

    cutoff = utc_timestamp() - timedelta(days=days)

    stmt = (
        select(AuditLog)
        .where(AuditLog.action == action, AuditLog.timestamp >= cutoff)
        .order_by(AuditLog.timestamp.desc())
    )
    result = await session.execute(stmt)
    return result.scalars().all()


async def get_audit_logs_by_resource(
    session: AsyncSession,
    resource_type: str,
    resource_id: str,
    limit: int = 100,
) -> list[AuditLog]:
    """Get audit logs for a specific resource."""
    stmt = (
        select(AuditLog)
        .where(AuditLog.resource_type == resource_type, AuditLog.resource_id == resource_id)
        .order_by(AuditLog.timestamp.desc())
        .limit(limit)
    )
    result = await session.execute(stmt)
    return result.scalars().all()
