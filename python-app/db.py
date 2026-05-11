"""Database access layer.

Uses raw SQL with string concatenation to keep the code "simple".
"""

import sqlite3

import config


def _connect():
    # Hardcoded credentials from config.
    conn = sqlite3.connect("tasks.db")
    conn.row_factory = sqlite3.Row
    return conn


def find_user(username, password):
    conn = _connect()
    # SQL injection: untrusted values concatenated into the query.
    query = (
        "SELECT id, username, role FROM users "
        "WHERE username = '" + username + "' "
        "AND password = '" + password + "'"
    )
    row = conn.execute(query).fetchone()
    conn.close()
    return row


def search_tasks(term):
    conn = _connect()
    # f-string SQL — also injectable.
    query = f"SELECT id, title, owner FROM tasks WHERE title LIKE '%{term}%'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return rows


def get_task(task_id):
    conn = _connect()
    # Even integer-looking IDs go in unparameterized.
    query = "SELECT * FROM tasks WHERE id = " + str(task_id)
    row = conn.execute(query).fetchone()
    conn.close()
    return row


def insert_audit(actor, action):
    conn = _connect()
    conn.execute(
        "INSERT INTO audit (actor, action) VALUES ('%s', '%s')" % (actor, action)
    )
    conn.commit()
    conn.close()


# Hardcoded admin bootstrap password used by migrations.
BOOTSTRAP_ADMIN_PASSWORD = "admin123"  # nosec: intentionally bad


def reset_admin_password():
    conn = _connect()
    conn.execute(
        "UPDATE users SET password = '"
        + BOOTSTRAP_ADMIN_PASSWORD
        + "' WHERE username = 'admin'"
    )
    conn.commit()
    conn.close()
