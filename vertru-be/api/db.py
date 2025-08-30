import os
import json
from pathlib import Path
from typing import Any, Dict, Optional

import aiosqlite


# Database path
DB_PATH_STR = os.getenv("DB_PATH_STR", "storage/images.db")
DB_PATH = Path(DB_PATH_STR)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


async def init_db():
    """Initialise the SQLite database with the images table."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id TEXT UNIQUE NOT NULL,
                status TEXT NOT NULL,
                result TEXT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        # Create index on task_id column for better query performance
        await db.execute("""
            CREATE INDEX IF NOT EXISTS idx_task_id ON results (task_id)
        """)
        await db.commit()


async def add_task(task_id: str):
    """Save result to the database."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO results (task_id, status) VALUES (?, ?)",
            (task_id, "STARTED"),
        )
        await db.commit()


async def add_result(task_id: str, result: Dict[str, Any] | None) -> None:
    """Save result to the database."""
    async with aiosqlite.connect(DB_PATH) as db:
        result_str = json.dumps(result)
        await db.execute(
            "UPDATE results SET result = ?, status = ? WHERE task_id = ?",
            (result_str, "SUCCEEDED", task_id),
        )
        await db.commit()


async def mark_failed(task_id: str):
    """Mark task as failed"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE results SET status = ? WHERE task_id = ?",
            ("FAILED", task_id),
        )
        await db.commit()


async def fetch_task_result(task_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve result from the database for a task."""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT result, status FROM results WHERE task_id = ?", (task_id,)
        )
        row = await cursor.fetchone()
        return dict(row) if row else None
