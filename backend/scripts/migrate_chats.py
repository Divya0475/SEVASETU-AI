"""
Simple migration script to assign existing chats with NULL user_id
to a new 'migrated' user so older conversations become accessible.

Run: python backend\scripts\migrate_chats.py
"""

from backend.database.database import get_cursor, close_connection
from backend.auth.password import hash_password


def ensure_migration_user(email="migrated@local"):
    """Ensure a user exists for the given email. Returns user_id."""

    conn, cursor = get_cursor()

    cursor.execute("SELECT id FROM users WHERE email=?", (email,))

    r = cursor.fetchone()

    if r:
        uid = r["id"]
    else:
        pwd = hash_password("migrated_password")
        cursor.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)", ("Migrated", email, pwd))
        conn.commit()
        uid = cursor.lastrowid

    close_connection(conn)

    return uid


def migrate_chats_to_user(user_id):
    """Assign chats with NULL or empty user_id to the provided user_id."""

    conn, cursor = get_cursor()

    cursor.execute("SELECT COUNT(*) as c FROM chats WHERE user_id IS NULL OR user_id = ''")

    cnt = cursor.fetchone()["c"]

    if cnt == 0:
        print("No chats to migrate.")
        close_connection(conn)
        return 0

    cursor.execute("UPDATE chats SET user_id=? WHERE user_id IS NULL OR user_id = ''", (user_id,))

    conn.commit()

    print(f"Migrated {cnt} chats to user id {user_id}")

    close_connection(conn)

    return cnt


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()

    parser.add_argument("--email", help="Target user email for migrated chats", default="migrated@local")

    args = parser.parse_args()

    uid = ensure_migration_user(args.email)

    migrated = migrate_chats_to_user(uid)

    print('Migration complete. Migrated:', migrated)
