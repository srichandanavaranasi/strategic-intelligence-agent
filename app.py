import streamlit as st
import pandas as pd
from datetime import date
from backend.database import (
    create_database,
    add_competitor,
    add_event,
    get_all_events,
    get_competitor_by_name
)

from backend.analysis_engine import analyse_event

st.set_page_config(
    page_title="Strategic Intelligence Agent",
    page_icon="📊",
    layout="wide"
)
create_database()

st.title("📊 Strategic Intelligence Agent")
st.caption("AI-Powered Competitive Intelligence")

st.info("Prototype mode — fictional data and mock analysis")

if "events" not in st.session_state:
    st.session_state.events = []

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Add Competitor Event",
        "Strategic Analysis",
        "Historical Memory",
        "Company Response"
    ]
)

# Dashboard
if page == "Dashboard":

    st.header("Overview")

    events = st.session_state.events

    competitors = {
        event["competitor"] for event in events
    }

    col1, col2, col3 = st.columns(3)

    col1.metric("Competitors", len(competitors))
    col2.metric("Total Events", len(events))
    col3.metric("Memory Status", "Demo")

    st.subheader("Recent Competitor Activities")

    if events:
        st.dataframe(
            pd.DataFrame(events),
            use_container_width=True
        )
    else:
        st.info("No competitor events added yet.")

    # NEW CODE STARTS HERE
    st.subheader("Saved Company Responses")

    responses_found = False

    for event in st.session_state.events:
        if event.get("response"):
            responses_found = True
            response = event["response"]

            with st.expander(event["competitor"]):
                st.write("Event:", event["description"])
                st.write("Decision:", response["decision"])
                st.write("Reason:", response["reason"])
                st.write("Outcome:", response["outcome"])

    if not responses_found:
        st.info("No company responses recorded yet.")

    # NEW CODE ENDS HERE


# Add Event
elif page == "Add Competitor Event":

    st.header("Add Competitor Event")

    with st.form("event_form"):

        competitor = st.text_input("Competitor Name")

        event_type = st.selectbox(
            "Event Type",
            [
                "pricing_change",
                "product_launch",
                "market_expansion",
                "partnership",
                "marketing_strategy"
            ]
        )

        description = st.text_area("Event Description")

        event_date = st.date_input(
            "Event Date",
            value=date.today()
        )

        source_url = st.text_input("Source URL")

        evidence_status = st.selectbox(
            "Evidence Status",
            [
                "fictional_demo",
                "unverified",
                "reported",
                "verified"
            ]
        )

        submitted = st.form_submit_button("Save Event")

    if submitted:

        if not competitor.strip() or not description.strip():
            st.error("Please enter the name and description.")

        elif evidence_status == "verified" and not source_url:
            st.error("Please provide an evidence source.")

        else:
    existing_competitor = get_competitor_by_name(competitor)

    if existing_competitor:
        competitor_id = existing_competitor["competitor_id"]
    else:
        competitor_id = add_competitor(
            competitor,
            "Unknown",
            ""
        )

    event = {
        "competitor_id": competitor_id,
        "event_type": event_type,
        "description": description,
        "event_date": str(event_date),
        "source_url": source_url or "",
        "evidence_status": evidence_status
    }

    add_event(event)

    st.success("Event saved successfully in SQLite!")

# Strategic Analysis
elif page == "Strategic Analysis":

    st.header("Strategic Analysis")

    events = st.session_state.events

    if not events:
        st.warning("Add a competitor event first.")

    else:
        index = st.selectbox(
            "Select Event",
            range(len(events)),
            format_func=lambda i: (
                events[i]["competitor"] + " — "
                + events[i]["description"]
            )
        )

        event = events[index]

        st.write(event["description"])

        if st.button("Analyse Event"):

            st.warning("Mock analysis — AI not connected yet.")

            st.subheader("Potential Business Impact")

            if event["event_type"] == "pricing_change":
                st.write(
                    "Possible pricing pressure and "
                    "increased competition."
                )
            else:
                st.write(
                    "Evaluate the event's relevance "
                    "to our company's strategy."
                )

            st.subheader("Strategic Options")

            st.write("**Respond:** Evaluate competitive action.")
            st.write("**Monitor:** Observe market reactions.")
            st.write("**No Action:** Maintain current strategy.")

# Historical Memory
elif page == "Historical Memory":

    st.header("Strategic Memory")

    query = st.text_input(
        "Ask about previous competitor activities"
    )

    if st.button("Recall Memory"):
        st.info(
            "Hindsight integration will be connected here."
        )

    with st.expander("Example fictional memory"):
        st.write("Competitor: AlphaTech")
        st.write("Event: Reduced price by 15%")
        st.write("Response: Introduced premium feature")
        st.write("Illustrative outcome: Trial sign-ups rose 12%")

# Company Response
elif page == "Company Response":

    st.header("Record Company Response")

    if not st.session_state.events:
        st.warning("Add a competitor event first.")

    else:
        index = st.selectbox(
            "Related Event",
            range(len(st.session_state.events)),
            format_func=lambda i: (
                st.session_state.events[i]["description"]            )
        )

        decision = st.selectbox(
            "Strategic Decision",
            ["Respond", "Monitor", "No Action"]
        )

        reason = st.text_area("Reason for Decision")
        outcome = st.text_area("Recorded Outcome (if known)")

        if st.button("Save Response"):
            st.session_state.events[index]["response"] = {
                "decision": decision,
                "reason": reason,
                "outcome": outcome or "Pending"
            }

            st.success("Response saved in this demo session!")
