"""
Async SQLite database — scan result persistence.
"""

from datetime import UTC, datetime
import os
from pathlib import Path

from sqlalchemy import inspect, text
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.schema import CreateColumn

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


def utc_timestamp() -> datetime:
    """UTC value for the existing TIMESTAMP WITHOUT TIME ZONE columns."""
    return datetime.now(UTC).replace(tzinfo=None)


def _initialize_schema(conn) -> None:
    """Create fresh tables and bring pre-existing installations up to the ORM schema."""
    from .audit_models import AuditLog
    from .models import ScanResult, User

    # Serialize the check-then-create operations across API replicas.
    if conn.dialect.name == "postgresql":
        conn.execute(text("SELECT pg_advisory_xact_lock(hashtext('agrivision_schema'))"))
    elif conn.dialect.name == "sqlite":
        conn.exec_driver_sql("BEGIN IMMEDIATE")

    Base.metadata.create_all(conn)
    inspector = inspect(conn)
    for table, additions in (
        (ScanResult.__table__, ("plot_id", "user_id", "deleted_at")),
        (User.__table__, ("email", "is_active", "is_superuser", "created_at", "updated_at", "last_login")),
    ):
        existing = {col["name"] for col in inspector.get_columns(table.name)}
        for name in additions:
            if name not in existing:
                definition = CreateColumn(table.c[name]).compile(dialect=conn.dialect)
                conn.exec_driver_sql(f"ALTER TABLE {table.name} ADD COLUMN {definition}")
                if name in ("is_active", "is_superuser"):
                    conn.execute(text(f"UPDATE users SET {name} = :value"), {"value": name == "is_active"})

    # Older releases created three compound indexes with the right names but
    # the same (scan_type, timestamp) columns. Check the definitions as well.
    for table in (ScanResult.__table__, AuditLog.__table__):
        existing = {idx["name"]: idx["column_names"] for idx in inspector.get_indexes(table.name)}
        for index in table.indexes:
            if existing.get(index.name) == list(index.columns.keys()):
                continue
            if index.name in existing:
                index.drop(conn)
            index.create(conn)

    # create_all adds the unique email constraint only for new users tables.
    email_constraints = inspector.get_unique_constraints("users")
    if not any(item["column_names"] == ["email"] for item in email_constraints):
        conn.exec_driver_sql("CREATE UNIQUE INDEX IF NOT EXISTS ix_users_email ON users (email)")


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(_initialize_schema)


async def get_db():
    """FastAPI dependency — yields an async DB session."""
    async with AsyncSessionLocal() as session:
        yield session
