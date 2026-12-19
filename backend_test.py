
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

    # Add two fictional competitors
    alpha_id = add_competitor(
        "AlphaTech",
        "Technology",
        "https://alphatech.example.com"
    )

    beta_id = add_competitor(
        "BetaCloud",
        "Cloud Computing",
        "https://betacloud.example.com"
    )

    # Add three fictional competitor events
    event1 = add_event({
        "competitor_id": alpha_id,
        "event_type": "product_launch",
        "description": "AlphaTech launched a new software product.",
        "evidence_status": "fictional_demo"
    })

    event2 = add_event({
        "competitor_id": alpha_id,
        "event_type": "pricing_change",
        "description": "AlphaTech introduced a promotional price.",
        "evidence_status": "fictional_demo"
    })

    event3 = add_event({
        "competitor_id": beta_id,
        "event_type": "service_expansion",
        "description": "BetaCloud expanded its cloud services.",
        "evidence_status": "fictional_demo"
    })

    # Add strategic responses
    response1 = add_response(
        event1,
        "Monitor",
        "Observe customer response to the new product."
    )

    response2 = add_response(
        event3,
        "Respond",
        "Evaluate opportunities in the expanded cloud market."
    )

    # Add outcomes
    add_outcome(
        response1,
        "customer_interest",
        "Demo customer interest recorded.",
        "fictional_demo"
    )

    add_outcome(
        response2,
        "market_opportunity",
        "Demo market opportunity recorded.",
        "fictional_demo"
    )

    # Retrieve and display records
    print("\nALPHATECH EVENTS:")
    print(get_events(alpha_id))

    print("\nBETACLOUD EVENTS:")
    print(get_events(beta_id))

    print("\nALPHATECH HISTORY:")
    print(get_history(alpha_id))

    print("\nBETACLOUD HISTORY:")
    print(get_history(beta_id))

    print("\nBACKEND INTEGRATION TEST PASSED!")


if __name__ == "__main__":
    test_backend()
