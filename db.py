from collections.abc import Iterator 
from contextlib import closing
import sqlite3
import psycopg
import os

def get_connection() -> psycopg.Connection:
    return psycopg.connect(host="localhost", dbname="fastapi_practice", user="postgres", password=os.environ["PG_PASSWORD"])
        
def init_db() -> None:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(''' CREATE TABLE IF NOT EXISTS tasks (
        id SERIAL PRIMARY KEY, task_name TEXT NOT NULL, deadline TEXT NOT NULL, done BOOLEAN DEFAULT False);''' )

def add_task_to_db(task_name: str, deadline: str) -> None:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(" INSERT INTO tasks (task_name, deadline) VALUES (%s, %s);",(task_name, deadline))

def get_all_tasks() -> list:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(" SELECT * FROM tasks")
        rows = cur.fetchall() 
        return rows
    
def mark_done(task_id: int) -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET done = True WHERE tasks.id = (%s);", (task_id, ))
        cnt_mr_done = cur.rowcount
        return cnt_mr_done

def delete_task(task_id: int) -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id = %s;", (task_id, ))
        count_del = cur.rowcount
        return count_del
    
def iter_task() -> Iterator[tuple]:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks;")
        for task in cur:
            yield task


def iter_undone_tasks() -> Iterator[tuple]:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks WHERE done != True;")
        for task in cur:
            yield task 

def count_tasks() -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM tasks;")
        count = cur.fetchone() 
        return count[0]

def get_task(task_id: int) -> tuple | None:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks WHERE id = %s;", (task_id, ))
        task = cur.fetchone()
        return task
