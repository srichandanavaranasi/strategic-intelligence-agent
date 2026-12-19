# Database operations for Strategic Intelligence Agent

# This file will contain:
# 1. Database connection
# 2. Competitor table
# 3. Competitor events table
# 4. Company responses table
# 5. Response outcomes table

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
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS competitors (
        competitor_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        industry TEXT,
        website TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events (
        event_id INTEGER PRIMARY KEY AUTOINCREMENT,
        competitor_id INTEGER,
        event_type TEXT,
        description TEXT,
        event_date TEXT,
        source_url TEXT,
        evidence_status TEXT,
        FOREIGN KEY (competitor_id)
            REFERENCES competitors(competitor_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS responses (
        response_id INTEGER PRIMARY KEY AUTOINCREMENT,
        event_id INTEGER,
        decision TEXT,
        reason TEXT,
        decision_date TEXT,
        FOREIGN KEY (event_id) REFERENCES events(event_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS outcomes (
        outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
        response_id INTEGER,
        metric TEXT,
        result TEXT,
        evidence_status TEXT,
        FOREIGN KEY (response_id)
            REFERENCES responses(response_id)
    )
    """)

    conn.commit()
    conn.close()


def add_competitor(name, industry, website):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO competitors (name, industry, website) VALUES (?, ?, ?)",
        (name, industry, website)
    )

    competitor_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return competitor_id


def add_event(event):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO events
        (competitor_id, event_type, description, event_date,
         source_url, evidence_status)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        event.get("competitor_id"),
        event.get("event_type"),
        event.get("description"),
        event.get("event_date", str(date.today())),
        event.get("source_url", ""),
        event.get("evidence_status", "fictional_demo")
    ))

    event_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return event_id


def get_events(competitor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM events WHERE competitor_id = ?",
        (competitor_id,)
    )

    events = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return events


def add_response(event_id, decision, reason):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO responses
        (event_id, decision, reason, decision_date)
        VALUES (?, ?, ?, ?)
    """, (event_id, decision, reason, str(date.today())))

    response_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return response_id


def add_outcome(response_id, metric, result, evidence_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO outcomes
        (response_id, metric, result, evidence_status)
        VALUES (?, ?, ?, ?)
    """, (response_id, metric, result, evidence_status))

    outcome_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return outcome_id


def get_history(competitor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            competitors.name AS competitor,
            events.event_id,
            events.event_type,
            events.description,
            events.event_date,
            events.evidence_status,
            responses.response_id,
            responses.decision,
            responses.reason,
            responses.decision_date,
            outcomes.metric,
            outcomes.result,
            outcomes.evidence_status AS outcome_evidence
        FROM events
        JOIN competitors
            ON events.competitor_id = competitors.competitor_id
        LEFT JOIN responses
            ON events.event_id = responses.event_id
        LEFT JOIN outcomes
            ON responses.response_id = outcomes.response_id
        WHERE competitors.competitor_id = ?
        ORDER BY events.event_date DESC
    """, (competitor_id,))

    history = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return history

def get_competitor_by_name(name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM competitors WHERE name = ?",
        (name,)
    )

    competitor = cursor.fetchone()
    conn.close()

    return dict(competitor) if competitor else None
def get_all_events():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            competitors.name AS competitor,
            events.competitor_id,
            events.event_id,
            events.event_type,
            events.description,
            events.event_date,
            events.source_url,
            events.evidence_status
        FROM events
        JOIN competitors
            ON events.competitor_id = competitors.competitor_id
        ORDER BY events.event_date DESC
    """)

    events = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return events
if __name__ == "__main__":
    create_database()
    print("Database and all four tables created successfully!")

