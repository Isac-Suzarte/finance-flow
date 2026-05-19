import sqlite3
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'instance' / 'despesas.db'
print('db path =', p)
conn = sqlite3.connect(p)
cur = conn.cursor()
print('tables:', cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
for t in ['users', 'expenses']:
    try:
        print(t, cur.execute(f"PRAGMA table_info({t})").fetchall())
    except Exception as e:
        print('error', t, e)
conn.close()
