"""Add performance indexes to scans table

Revision ID: 002
Revises: 001
Create Date: 2026-11-30

Purpose: Add indexes on high-query columns to improve history retrieval performance
Evidence: backend/app/api/routes/history.py line 47 uses ORDER BY timestamp DESC LIMIT N

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '002'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _existing_index_names(table_name: str) -> set[str]:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if not inspector.has_table(table_name):
        return set()
    return {idx["name"] for idx in inspector.get_indexes(table_name) if idx.get("name")}


def upgrade() -> None:
    """
    Add indexes on scans table columns that are frequently queried, guarding against
    pre-existing indexes created by Base.metadata.create_all().
    """
    existing = _existing_index_names("scans")
    indexes_to_create = [
        ("ix_scans_timestamp", ["timestamp"]),
        ("ix_scans_scan_type", ["scan_type"]),
        ("ix_scans_disease_type", ["disease_type"]),
        ("ix_scans_scan_type_timestamp", ["scan_type", "timestamp"]),
    ]
    for name, cols in indexes_to_create:
        if name not in existing:
            op.create_index(name, "scans", cols, unique=False)


def downgrade() -> None:
    """Remove all indexes managed by this migration if present."""
    existing = _existing_index_names("scans")
    for name in (
        "ix_scans_scan_type_timestamp",
        "ix_scans_disease_type",
        "ix_scans_scan_type",
        "ix_scans_timestamp",
    ):
        if name in existing:
            op.drop_index(name, "scans")
