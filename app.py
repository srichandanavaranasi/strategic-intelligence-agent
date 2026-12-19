
import sqlite3
from pathlib import Path
from datetime import date

DB_PATH = Path(__file__).resolve().parent.parent / "strategic.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_database():
    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS competitors (
                competitor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                industry TEXT,
                website TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                competitor_id INTEGER NOT NULL,
                event_type TEXT NOT NULL,
                description TEXT NOT NULL,
                event_date TEXT NOT NULL,
                source_url TEXT,
                evidence_status TEXT,
                FOREIGN KEY (competitor_id)
                    REFERENCES competitors(competitor_id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS responses (
                response_id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id INTEGER NOT NULL,
                decision TEXT NOT NULL,
                reason TEXT NOT NULL,
                response_date TEXT NOT NULL,
                FOREIGN KEY (event_id)
                    REFERENCES events(event_id)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS outcomes (
                outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
                response_id INTEGER NOT NULL,
                metric TEXT NOT NULL,
                result TEXT NOT NULL,
                evidence_status TEXT,
                FOREIGN KEY (response_id)
                    REFERENCES responses(response_id)
            )
        """)


def add_competitor(name, industry, website):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO competitors (name, industry, website)
            VALUES (?, ?, ?)
            """,
            (name, industry, website)
        )
        return cursor.lastrowid


def get_competitor_by_name(name):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM competitors WHERE name = ?",
            (name,)
        ).fetchone()
        return dict(row) if row else None


def add_event(event):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO events (
                competitor_id,
                event_type,
                description,
                event_date,
                source_url,
                evidence_status
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                event["competitor_id"],
                event["event_type"],
                event["description"],
                event["event_date"],
                event.get("source_url", ""),
                event.get("evidence_status", "unverified")
            )
        )
        return cursor.lastrowid


def get_events(competitor_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT * FROM events
            WHERE competitor_id = ?
            ORDER BY event_date DESC
            """,
            (competitor_id,)
        ).fetchall()
        return [dict(row) for row in rows]


def get_all_events():
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                events.event_id,
                events.competitor_id,
                competitors.name AS competitor,
                events.event_type,
                events.description,
                events.event_date,
                events.source_url,
                events.evidence_status
            FROM events
            JOIN competitors
                ON events.competitor_id = competitors.competitor_id
            ORDER BY events.event_date DESC
            """
        ).fetchall()
        return [dict(row) for row in rows]


def add_response(event_id, decision, reason):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO responses (
                event_id,
                decision,
                reason,
                response_date
            )
            VALUES (?, ?, ?, ?)
            """,
            (event_id, decision, reason, str(date.today()))
        )
        return cursor.lastrowid


def add_outcome(response_id, metric, result, evidence_status):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO outcomes (
                response_id,
                metric,
                result,
                evidence_status
            )
            VALUES (?, ?, ?, ?)
            """,
            (response_id, metric, result, evidence_status)
        )
        return cursor.lastrowid


def get_history(competitor_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT
                competitors.name AS competitor,
                events.event_id,
                events.description,
                responses.response_id,
                responses.decision,
                responses.reason,
                responses.response_date,
                outcomes.outcome_id,
                outcomes.metric,
                outcomes.result,
                outcomes.evidence_status
            FROM competitors
            JOIN events
                ON competitors.competitor_id = events.competitor_id
            LEFT JOIN responses
                ON events.event_id = responses.event_id
            LEFT JOIN outcomes
                ON responses.response_id = outcomes.response_id
            WHERE competitors.competitor_id = ?
            ORDER BY responses.response_date DESC
            """,
            (competitor_id,)
        ).fetchall()
        return [dict(row) for row in rows]


if __name__ == "__main__":
    create_database()
    print("Database and all four tables created successfully!")
