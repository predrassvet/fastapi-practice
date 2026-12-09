import psycopg
import os

with psycopg.connect(host="localhost", dbname="fastapi_practice", user="postgres", password=os.environ["PG_PASSWORD"]) as conn:
    cur = conn.cursor()
    cur.execute("SELECT version()")
    res = cur.fetchone()
    print(res)

with psycopg.connect(host="localhost", dbname="fastapi_practice", user="postgres", password=os.environ["PG_PASSWORD"]) as conn:
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS tasks (id SERIAL PRIMARY KEY, task_name TEXT NOT NULL, deadline TEXT NOT NULL, done BOOLEAN DEFAULT FALSE);")

with psycopg.connect(host="localhost", dbname="fastapi_practice", user="postgres", password=os.environ["PG_PASSWORD"]) as conn:
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (task_name, deadline) VALUES (%s, %s)",("read", "10-03-2024"))

with psycopg.connect(host="localhost", dbname="fastapi_practice", user="postgres", password=os.environ["PG_PASSWORD"]) as conn:
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    tasks = cur.fetchone()
    print(tasks)