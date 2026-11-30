#!/usr/bin/env python3
"""Add missing database columns for 10/10 improvements."""

import sys
sys.path.insert(0, '.')

from app.db.database import engine
from sqlalchemy import text


async def add_columns():
    async with engine.begin() as conn:
        # Check existing columns
        result = await conn.execute(text("PRAGMA table_info(scans)"))
        cols = [row[1] for row in result.fetchall()]
        print('Existing columns:', cols)
        
        # Add missing columns
        if 'user_id' not in cols:
            await conn.execute(text('ALTER TABLE scans ADD COLUMN user_id VARCHAR'))
            print('Added user_id column')
        if 'deleted_at' not in cols:
            await conn.execute(text('ALTER TABLE scans ADD COLUMN deleted_at DATETIME'))
            print('Added deleted_at column')
        
        # Add indexes
        result = await conn.execute(text("SELECT name FROM sqlite_master WHERE type='index' AND name LIKE 'ix_scans_%'"))
        idxs = [row[0] for row in result.fetchall()]
        print('Existing indexes:', idxs)
        
        if 'ix_scans_user_id' not in idxs:
            await conn.execute(text('CREATE INDEX IF NOT EXISTS ix_scans_user_id ON scans (user_id)'))
            print('Added ix_scans_user_id index')
        if 'ix_scans_deleted_at' not in idxs:
            await conn.execute(text('CREATE INDEX IF NOT EXISTS ix_scans_deleted_at ON scans (deleted_at)'))
            print('Added ix_scans_deleted_at index')
        
        # Verify
        result = await conn.execute(text("PRAGMA table_info(scans)"))
        cols = [row[1] for row in result.fetchall()]
        print('Final columns:', cols)


if __name__ == '__main__':
    import asyncio
    asyncio.run(add_columns())