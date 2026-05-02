import sqlite3
import json
from datetime import datetime

def init_db():
    with sqlite3.connect("bugfixer.db") as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            status TEXT DEFAULT 'pending',
            error_log TEXT,
            stack_trace TEXT,
            user_feedback TEXT,
            diagnostic TEXT,
            patch TEXT,
            test TEXT,
            review TEXT,
            created_at TEXT,
            updated_at TEXT
        )""")

def create_task(error_log, stack_trace, user_feedback):
    now = datetime.utcnow().isoformat()
    with sqlite3.connect("bugfixer.db") as conn:
        cur = conn.execute(
            "INSERT INTO tasks (status, error_log, stack_trace, user_feedback, created_at, updated_at) VALUES (?,?,?,?,?,?)",
            ("pending", error_log, stack_trace, user_feedback, now, now)
        )
        return cur.lastrowid

def update_task(task_id, **kwargs):
    fields = ", ".join(f"{k}=?" for k in kwargs)
    values = list(kwargs.values()) + [datetime.utcnow().isoformat(), task_id]
    with sqlite3.connect("bugfixer.db") as conn:
        conn.execute(f"UPDATE tasks SET {fields}, updated_at=? WHERE id=?", values)

def get_task(task_id):
    with sqlite3.connect("bugfixer.db") as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        if row:
            d = dict(row)
            d["diagnostic"] = json.loads(d["diagnostic"]) if d["diagnostic"] else None
            return d
        return None

def list_tasks(limit=20):
    with sqlite3.connect("bugfixer.db") as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]
