"""Add optional plot_id column to scans table for real multi-scan progression

Revision ID: 003
Revises: 002
Create Date: 2026-11-30

"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "003"
down_revision: str | None = "002"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def _column_names(table_name: str) -> set[str]:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if not inspector.has_table(table_name):
        return set()
    return {col["name"] for col in inspector.get_columns(table_name)}


def _index_names(table_name: str) -> set[str]:
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    if not inspector.has_table(table_name):
        return set()
    return {idx["name"] for idx in inspector.get_indexes(table_name) if idx.get("name")}


def upgrade() -> None:
    """Add nullable plot_id column and index on scans if not already present."""
    if "plot_id" not in _column_names("scans"):
        op.add_column("scans", sa.Column("plot_id", sa.String(), nullable=True))
    if "ix_scans_plot_id" not in _index_names("scans"):
        op.create_index("ix_scans_plot_id", "scans", ["plot_id"], unique=False)


def downgrade() -> None:
    """Remove plot_id index and column if present."""
    if "ix_scans_plot_id" in _index_names("scans"):
        op.drop_index("ix_scans_plot_id", "scans")
    if "plot_id" in _column_names("scans"):
        op.drop_column("scans", "plot_id")
