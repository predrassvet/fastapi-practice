from collections.abc import Iterator 
from contextlib import closing
import sqlite3
DB_PATH = "task.db"
def init_db() -> None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute(''' CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY, task_name TEXT NOT NULL, deadline TEXT NOT NULL, done BOOLEAN DEFAULT False)''' )
        conn.commit()

def add_task_to_db(task_name: str, deadline: str) -> None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute(" INSERT INTO tasks (task_name, deadline) VALUES (?, ?)",(task_name, deadline))
        conn.commit()

def get_all_tasks() -> list:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute(" SELECT * FROM tasks")
        rows = cur.fetchall() 
        return rows
    
def mark_done(task_id: int) -> int:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET done = True WHERE tasks.id = (?)", (task_id, ))
        cnt_mr_done = cur.rowcount
        conn.commit()
        return cnt_mr_done

def delete_task(task_id: int) -> int:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id = ?", (task_id, ))
        count_del = cur.rowcount
        conn.commit()
        return count_del
    
def iter_task() -> Iterator[tuple]:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks")
        for task in cur:
            yield task


def iter_undone_tasks() -> Iterator[tuple]:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks WHERE done != 1")
        for task in cur:
            yield task 

def count_tasks() -> int:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM tasks")
        count = cur.fetchone() 
        return count[0]

def get_task(task_id: int) -> tuple | None:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks WHERE id = ?", (task_id, ))
        task = cur.fetchone()
        conn.commit()
        return task
