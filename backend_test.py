
from backend.database import (
    create_database,
    add_competitor,
    add_event,
    get_events,
    add_response,
    add_outcome,
    get_history
)

def test_backend():
    create_database()

    competitor_id = add_competitor(
        "Demo Company",
        "Technology",
        "https://example.com"
    )

    event_id = add_event({
        "competitor_id": competitor_id,
        "event_type": "product_launch",
        "description": "Demo product launch",
        "evidence_status": "fictional_demo"
    })

    response_id = add_response(
        event_id,
        "Monitor",
        "Wait and observe market response"
    )

    add_outcome(
        response_id,
        "market_response",
        "Demo outcome recorded",
        "fictional_demo"
    )

    print("Events:", get_events(competitor_id))
    print("History:", get_history(competitor_id))
    print("BACKEND INTEGRATION TEST PASSED!")

if __name__ == "__main__":
    test_backend()
from backend.database import get_connection

conn = get_connection()

tables = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print("\nDATABASE TABLES:")
for table in tables:
    print(table[0])

conn.close()