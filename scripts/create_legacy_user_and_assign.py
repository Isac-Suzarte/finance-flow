import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

p = Path(__file__).resolve().parents[1] / 'instance' / 'despesas.db'
print('db path =', p)
conn = sqlite3.connect(p)
cur = conn.cursor()

# Ensure users table exists
cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
if not cur.fetchone():
    raise RuntimeError('users table not found')

# Check for legacy user
cur.execute("SELECT id FROM users WHERE username=?", ('legacy',))
row = cur.fetchone()
if row:
    legacy_id = row[0]
    print('Legacy user exists with id', legacy_id)
else:
    pw = generate_password_hash('legacy-password')
    cur.execute("INSERT INTO users (username, password_hash) VALUES (?,?)", ('legacy', pw))
    legacy_id = cur.lastrowid
    print('Created legacy user with id', legacy_id)

# Assign expenses with NULL user_id
cur.execute("UPDATE expenses SET user_id=? WHERE user_id IS NULL", (legacy_id,))
count = conn.total_changes
print('Assigned', count, 'rows to legacy user')

conn.commit()
conn.close()
