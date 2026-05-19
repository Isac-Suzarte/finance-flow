import sqlite3
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'instance' / 'despesas.db'
print('db path =', p)
conn = sqlite3.connect(p)
cur = conn.cursor()
try:
    cur.execute("ALTER TABLE expenses ADD COLUMN user_id INTEGER")
    print('Added column user_id to expenses')
except Exception as e:
    print('Could not add column:', e)
conn.commit()
conn.close()
