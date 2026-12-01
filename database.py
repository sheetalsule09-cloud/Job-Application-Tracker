"""SQLite database operations for Job Application Tracker."""

import sqlite3
from pathlib import Path

DATABASE_NAME = Path(__file__).with_name("jobs.db")


def connect_db():
    """Create and return a database connection."""
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    """Create the applications table if it does not already exist."""
    with connect_db() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                location TEXT NOT NULL DEFAULT 'Not specified',
                applied_date TEXT NOT NULL DEFAULT 'Not specified',
                status TEXT NOT NULL,
                notes TEXT DEFAULT '',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def _as_tuples(rows):
    return [tuple(row) for row in rows]


def add_application(company, role, location, applied_date, status, notes=""):
    """Insert a new job application."""
    with connect_db() as connection:
        connection.execute(
            """
            INSERT INTO applications
                (company, role, location, applied_date, status, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (company, role, location, applied_date, status, notes),
        )
    print("Application added successfully!")


def view_applications():
    """Return all applications, newest first."""
    with connect_db() as connection:
        rows = connection.execute(
            """
            SELECT id, company, role, location, applied_date, status, notes, created_at
            FROM applications
            ORDER BY id DESC
            """
        ).fetchall()
    return _as_tuples(rows)


def search_applications(keyword):
    """Search applications by company name (case-insensitive)."""
    with connect_db() as connection:
        rows = connection.execute(
            """
            SELECT id, company, role, location, applied_date, status, notes, created_at
            FROM applications
            WHERE company LIKE ? COLLATE NOCASE
            ORDER BY id DESC
            """,
            (f"%{keyword}%",),
        ).fetchall()
    return _as_tuples(rows)


def update_application_status(application_id, status):
    """Update the status of an application."""
    with connect_db() as connection:
        cursor = connection.execute(
            "UPDATE applications SET status = ? WHERE id = ?",
            (status, application_id),
        )
        if cursor.rowcount == 0:
            print(f"No application found with ID {application_id}.")
        else:
            print("Application status updated successfully!")


def delete_application(application_id):
    """Delete an application by its ID."""
    with connect_db() as connection:
        cursor = connection.execute(
            "DELETE FROM applications WHERE id = ?",
            (application_id,),
        )
        if cursor.rowcount == 0:
            print(f"No application found with ID {application_id}.")
        else:
            print("Application deleted successfully!")


def get_application_stats():
    """Return total applications and counts grouped by status."""
    with connect_db() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM applications"
        ).fetchone()[0]
        rows = connection.execute(
            "SELECT status, COUNT(*) AS count FROM applications GROUP BY status"
        ).fetchall()

    stats = {"total": total}
    stats.update({row["status"]: row["count"] for row in rows})
    return stats
