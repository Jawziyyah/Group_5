import os
from sqlalchemy import inspect, text

import db

url = os.environ.get("DATABASE_URL")
assert url, "DATABASE_URL is not set in this terminal"

engine = db.init(url, force=True)
print("Connected to host:", engine.url.host)
print("Tables:", sorted(inspect(engine).get_table_names()))

s = db.create_student("check_tmp@example.com", "Check", "T1", "x")
print("Wrote student id:", s["id"])
print("Read it back:", db.get_student(s["id"])["email"])

with engine.begin() as con:                       # clean up the test row
    con.execute(text("DELETE FROM students WHERE email = 'check_tmp@example.com'"))
print("Cleaned up. Postgres is working.")