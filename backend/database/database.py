import sqlite3
from pathlib import Path


# ==========================================================
# PROJECT ROOT
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]


# ==========================================================
# DATABASE LOCATION
# ==========================================================

DATABASE_PATH = PROJECT_ROOT / "sevasetu.db"


# ==========================================================
# DATABASE CONNECTION
# ==========================================================

def get_connection():
    """
    Create and return a SQLite connection.
    """

    connection = sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )

    # Return rows like dictionaries
    connection.row_factory = sqlite3.Row

    # Enable Foreign Keys
    connection.execute(
        "PRAGMA foreign_keys = ON;"
    )

    return connection


# ==========================================================
# DATABASE CURSOR
# ==========================================================

def get_cursor():
    """
    Return connection and cursor.
    """

    connection = get_connection()

    cursor = connection.cursor()

    return connection, cursor


# ==========================================================
# CLOSE CONNECTION
# ==========================================================

def close_connection(connection):
    """
    Safely close database connection.
    """

    if connection:

        connection.close()


# ==========================================================
# TEST DATABASE
# ==========================================================

def test_database():
    """
    Test SQLite connection.
    """

    try:

        connection = get_connection()

        cursor = connection.cursor()

        cursor.execute("SELECT sqlite_version();")

        version = cursor.fetchone()[0]

        print("=" * 60)
        print("SQLite Connected Successfully")
        print("=" * 60)

        print(f"Database : {DATABASE_PATH}")

        print(f"SQLite Version : {version}")

        close_connection(connection)

        print("\nConnection Closed Successfully")

    except Exception as error:

        print("Database Error")

        print(error)


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":

    test_database()