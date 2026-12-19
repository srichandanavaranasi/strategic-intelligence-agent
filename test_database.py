
from backend.database import *

create_database()

# Add competitors
c1 = add_competitor("AlphaTech", "SaaS", "https://alphatech.example")
c2 = add_competitor("BetaCloud", "Cloud Software", "https://betacloud.example")

# Add events
e1 = add_event({
    "competitor_id": c1,
    "event_type": "pricing_change",
    "description": "Reduced subscription price by 15%",
    "evidence_status": "fictional_demo"
})

e2 = add_event({
    "competitor_id": c2,
    "event_type": "product_launch",
    "description": "Launched a new cloud product",
    "evidence_status": "fictional_demo"
})

# Add a company response
r1 = add_response(
    e1,
    "Monitor",
    "Observe customer and market reaction"
)

# Add an outcome
add_outcome(
    r1,
    "customer_retention",
    "Retention remained stable in the demo",
    "fictional_demo"
)

# Retrieve information
print("\nCOMPETITOR EVENTS:")
print(get_events(c1))

print("\nCOMPLETE HISTORY:")
print(get_history(c1))

print("\nBACKEND TEST COMPLETED!")
