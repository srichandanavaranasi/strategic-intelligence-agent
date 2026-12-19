"""
Hindsight adapter boundary.

The repository currently contains no Hindsight service URL, credentials,
SDK configuration, or verified API contract. These functions therefore
report that the external service is not configured rather than pretending
that a memory operation succeeded.

When the team provisions Hindsight, implement the official RETAIN/RECALL/
REFLECT calls here, using the exact SDK/API version supplied by the team.
"""
import os


def hindsight_status() -> dict:
    configured = bool(os.getenv("HINDSIGHT_BASE_URL"))
    return {
        "configured": configured,
        "message": (
            "Hindsight endpoint is configured; client implementation still needs verification."
            if configured else
            "Hindsight service is not configured. Using SQLite history as available context."
        ),
    }


def store_memory(content: str) -> dict:
    if not isinstance(content, str) or not content.strip():
        raise ValueError("content must be a non-empty string")
    return {
        "stored": False,
        "backend": "hindsight",
        "status": "not_configured",
        "message": "No verified Hindsight service connection is available yet.",
    }


def retrieve_memory(query: str) -> list:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    return []


def reflect_memory(query: str) -> dict:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    return {
        "available": False,
        "insight": "Hindsight reflection is unavailable until the service is configured.",
    }
