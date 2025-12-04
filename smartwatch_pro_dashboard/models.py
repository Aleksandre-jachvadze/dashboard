import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DB = 'data.db'

def get_conn():
    return sqlite3.connect(DB, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()
    # Users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    ''')
    # Device data (per user)
    c.execute('''
        CREATE TABLE IF NOT EXISTS device_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            date TEXT,
            steps INTEGER,
            heart_rate REAL,
            sleep_hours REAL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    # Alerts table (to store generated alerts)
    c.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            date TEXT,
            message TEXT,
            seen INTEGER DEFAULT 0,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    conn.commit()
    conn.close()

# Users
def add_user(username, password):
    conn = get_conn()
    c = conn.cursor()
    hashed = generate_password_hash(password)
    c.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed))
    conn.commit()
    conn.close()

def verify_user(username, password):
    conn = get_conn()
    c = conn.cursor()
    c.execute('SELECT id, username, password FROM users WHERE username=?', (username,))
    user = c.fetchone()
    conn.close()
    if user and check_password_hash(user[2], password):
        return user  # (id, username, password_hash)
    return None

def get_user_by_id(user_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute('SELECT id, username FROM users WHERE id=?', (user_id,))
    u = c.fetchone()
    conn.close()
    return u

def list_users():
    conn = get_conn()
    c = conn.cursor()
    c.execute('SELECT id, username FROM users')
    rows = c.fetchall()
    conn.close()
    return rows

# Device data
def insert_data(user_id, steps, heart_rate, sleep_hours, date):
    conn = get_conn()
    c = conn.cursor()
    c.execute('INSERT INTO device_data (user_id, date, steps, heart_rate, sleep_hours) VALUES (?, ?, ?, ?, ?)',
              (user_id, date, steps, heart_rate, sleep_hours))
    conn.commit()
    conn.close()

def fetch_user_data(user_id, limit=None):
    conn = get_conn()
    c = conn.cursor()
    q = 'SELECT date, steps, heart_rate, sleep_hours FROM device_data WHERE user_id=? ORDER BY date'
    if limit:
        q = q.replace('ORDER BY date', 'ORDER BY date DESC LIMIT ?')
        c.execute(q, (user_id, limit))
        rows = c.fetchall()
        rows = list(reversed(rows))  # because we selected DESC for limit
    else:
        c.execute(q, (user_id,))
        rows = c.fetchall()
    conn.close()
    return rows

def fetch_latest_user_data(user_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute('SELECT date, steps, heart_rate, sleep_hours FROM device_data WHERE user_id=? ORDER BY date DESC LIMIT 1', (user_id,))
    row = c.fetchone()
    conn.close()
    return row

# Alerts
def add_alert(user_id, date, message):
    conn = get_conn()
    c = conn.cursor()
    c.execute('INSERT INTO alerts (user_id, date, message, seen) VALUES (?, ?, ?, 0)', (user_id, date, message))
    conn.commit()
    conn.close()

def fetch_alerts(user_id, only_unseen=False):
    conn = get_conn()
    c = conn.cursor()
    if only_unseen:
        c.execute('SELECT id, date, message, seen FROM alerts WHERE user_id=? AND seen=0 ORDER BY date DESC', (user_id,))
    else:
        c.execute('SELECT id, date, message, seen FROM alerts WHERE user_id=? ORDER BY date DESC', (user_id,))
    rows = c.fetchall()
    conn.close()
    return rows

def mark_alert_seen(alert_id):
    conn = get_conn()
    c = conn.cursor()
    c.execute('UPDATE alerts SET seen=1 WHERE id=?', (alert_id,))
    conn.commit()
    conn.close()
