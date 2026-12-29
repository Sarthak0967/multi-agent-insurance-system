# Run from the backend folder: python -m utils.setup_db
from utils.db import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS policiesdetails (
    id SERIAL PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    provider TEXT
);
ALTER TABLE policiesdetails ADD COLUMN IF NOT EXISTS provider TEXT;
""")

conn.commit()
cur.close()
conn.close()

print("Table ready.")
