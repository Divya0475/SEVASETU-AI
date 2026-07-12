import os
import sys

# Ensure package imports resolve
sys.path.insert(0, os.path.abspath('.'))

from backend.database.models import create_tables
from backend.database.database import get_cursor, close_connection
from backend.scripts.migrate_chats import ensure_migration_user, migrate_chats_to_user


def setup_db():
    create_tables()


def insert_anonymous_chat():
    conn, cursor = get_cursor()

    cursor.execute("INSERT INTO chats(title) VALUES(?)", ("Old Chat",))

    chat_id = cursor.lastrowid

    cursor.execute("INSERT INTO messages(chat_id, role, content) VALUES(?,?,?)", (chat_id, 'user', 'Legacy message'))

    conn.commit()

    close_connection(conn)

    return chat_id


def get_chat_user_id(chat_id):
    conn, cursor = get_cursor()

    cursor.execute("SELECT user_id FROM chats WHERE id=?", (chat_id,))

    row = cursor.fetchone()

    close_connection(conn)

    return row["user_id"] if row else None


if __name__ == '__main__':
    setup_db()

    chat_id = insert_anonymous_chat()

    print('Inserted chat', chat_id)

    uid = ensure_migration_user('migration-test@example.com')

    migrated = migrate_chats_to_user(uid)

    print('Migrated count:', migrated)

    owner = get_chat_user_id(chat_id)

    print('Chat owner:', owner)

    assert str(owner) == str(uid)

    print('Migration test passed')
