"""Upgrade a database created before the user and scan schema additions."""

from sqlalchemy import create_engine, inspect, select
from sqlalchemy.orm import Session

from app.db.database import _initialize_schema
from app.db.models import User


def test_upgrade_preserves_users_and_repairs_existing_indexes(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'legacy.db'}")
    with engine.begin() as conn:
        conn.exec_driver_sql("CREATE TABLE users (id VARCHAR PRIMARY KEY, username VARCHAR, hashed_password VARCHAR)")
        conn.exec_driver_sql("INSERT INTO users VALUES ('original', 'farmer', 'old_hash')")
        conn.exec_driver_sql(
            "CREATE TABLE scans (id VARCHAR PRIMARY KEY, scan_type VARCHAR, disease_type VARCHAR, timestamp DATETIME)"
        )
        conn.exec_driver_sql("CREATE INDEX ix_scans_plot_id_timestamp ON scans (scan_type, timestamp)")

    for _ in range(2):
        with engine.begin() as conn:
            _initialize_schema(conn)

    with Session(engine) as session:
        original = session.scalars(select(User)).one()
        assert original.hashed_password == "old_hash"
        assert original.is_active and not original.is_superuser
        session.add(User(username="second", hashed_password="new_hash", email="second@example.org"))
        session.commit()

    indexes = {index["name"]: index["column_names"] for index in inspect(engine).get_indexes("scans")}
    assert indexes["ix_scans_plot_id_timestamp"] == ["plot_id", "timestamp"]
    assert indexes["ix_scans_scan_type_timestamp_user"] == ["scan_type", "timestamp", "user_id"]
    engine.dispose()
