import sqlite3
from pathlib import Path

p = Path(__file__).resolve().parents[1] / 'instance' / 'despesas.db'
print('db path =', p)
conn = sqlite3.connect(p)
cur = conn.cursor()

# Check any NULL user_id
cur.execute("SELECT COUNT(*) FROM expenses WHERE user_id IS NULL")
null_count = cur.fetchone()[0]
print('expenses with NULL user_id:', null_count)
if null_count > 0:
    raise RuntimeError('There are still NULL user_id values; run assignment script first')

# Begin migration: create new table with NOT NULL user_id and foreign key
cur.execute('PRAGMA foreign_keys=off')
cur.execute('BEGIN TRANSACTION')

cur.execute('''
CREATE TABLE IF NOT EXISTS expenses_new (
    id INTEGER PRIMARY KEY,
    date DATE NOT NULL,
    description VARCHAR(200) NOT NULL,
    category VARCHAR(80) NOT NULL,
    amount FLOAT NOT NULL,
    user_id INTEGER NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
''')

# Copy data
cur.execute('INSERT INTO expenses_new (id,date,description,category,amount,user_id) SELECT id,date,description,category,amount,user_id FROM expenses')

# Drop old and rename
cur.execute('DROP TABLE expenses')
cur.execute('ALTER TABLE expenses_new RENAME TO expenses')

cur.execute('COMMIT')
cur.execute('PRAGMA foreign_keys=on')

print('Migration completed: expenses.user_id is now NOT NULL')
conn.close()
