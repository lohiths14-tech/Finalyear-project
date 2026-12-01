"""
Async SQLite database — scan result persistence.
"""

import os
from pathlib import Path

from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

db_url = os.getenv("DATABASE_URL")
if db_url:
    DATABASE_URL = db_url
else:
    db_dir_env = os.getenv("DB_DIR", "./data")
    if db_dir_env == ":memory:":
        DATABASE_URL = "sqlite+aiosqlite:///:memory:"
    else:
        DB_DIR = Path(db_dir_env)
        DB_DIR.mkdir(parents=True, exist_ok=True)
        DATABASE_URL = f"sqlite+aiosqlite:///{DB_DIR / 'agrivision.db'}"

engine_kwargs = {"echo": False}
if DATABASE_URL.startswith("sqlite"):
    engine_kwargs["connect_args"] = {"check_same_thread": False}

engine = create_async_engine(DATABASE_URL, **engine_kwargs)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


class Base(DeclarativeBase):
    pass


def _ensure_additive_columns(sync_conn) -> None:
    """Safely add additive columns to existing SQLite/SQL tables on startup."""
    inspector = inspect(sync_conn)
    if not inspector.has_table("scans"):
        return
    cols = {c["name"] for c in inspector.get_columns("scans")}
    if "plot_id" not in cols:
        sync_conn.execute(text("ALTER TABLE scans ADD COLUMN plot_id VARCHAR"))
    if "user_id" not in cols:
        sync_conn.execute(text("ALTER TABLE scans ADD COLUMN user_id VARCHAR"))
    if "deleted_at" not in cols:
        sync_conn.execute(text("ALTER TABLE scans ADD COLUMN deleted_at DATETIME"))
    idxs = {i["name"] for i in inspector.get_indexes("scans") if i.get("name")}
    if "ix_scans_plot_id" not in idxs:
        sync_conn.execute(text("CREATE INDEX IF NOT EXISTS ix_scans_plot_id ON scans (plot_id)"))
    if "ix_scans_user_id" not in idxs:
        sync_conn.execute(text("CREATE INDEX IF NOT EXISTS ix_scans_user_id ON scans (user_id)"))
    if "ix_scans_deleted_at" not in idxs:
        sync_conn.execute(text("CREATE INDEX IF NOT EXISTS ix_scans_deleted_at ON scans (deleted_at)"))

    # Check if compound indexes exist, add with actual target columns if needed
    compound_indexes = {
        "ix_scans_scan_type_timestamp_user": "(scan_type, timestamp, user_id)",
        "ix_scans_disease_type_timestamp": "(disease_type, timestamp)",
        "ix_scans_plot_id_timestamp": "(plot_id, timestamp)",
        "ix_scans_user_id_timestamp": "(user_id, timestamp)",
    }
    for idx_name, cols_sql in compound_indexes.items():
        if idx_name not in idxs:
            sync_conn.execute(text(f"CREATE INDEX IF NOT EXISTS {idx_name} ON scans {cols_sql}"))

    # Create audit_logs table if not exists
    if not inspector.has_table("audit_logs"):
        sync_conn.execute(
            text("""
            CREATE TABLE audit_logs (
                id VARCHAR PRIMARY KEY,
                timestamp DATETIME,
                user_id VARCHAR,
                username VARCHAR,
                action VARCHAR NOT NULL,
                resource_type VARCHAR,
                resource_id VARCHAR,
                ip_address VARCHAR,
                user_agent VARCHAR,
                request_id VARCHAR,
                old_value TEXT,
                new_value TEXT,
                severity VARCHAR,
                message TEXT
            )
        """)
        )
        sync_conn.execute(
            text("CREATE INDEX IF NOT EXISTS ix_audit_logs_action_timestamp ON audit_logs (action, timestamp)")
        )


async def init_db():
    """Create all tables and ensure additive columns exist on startup."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await conn.run_sync(_ensure_additive_columns)


async def get_db():
    """FastAPI dependency — yields an async DB session."""
    async with AsyncSessionLocal() as session:
        yield session
