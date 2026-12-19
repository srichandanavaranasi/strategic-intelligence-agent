import streamlit as st
import pandas as pd
from datetime import date
from backend.database import (
    create_database,
    add_competitor,
    add_event,
    get_events,
    get_all_events,
    get_competitor_by_name,
    get_history,
    add_response,
    add_outcome
)
create_database()


st.set_page_config(
    page_title="Strategic Intelligence Agent",
    page_icon="📊",
    layout="wide"
)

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

    events = get_all_events()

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
            existing_competitor = get_competitor_by_name(competitor.strip())

            if existing_competitor:
                competitor_id = existing_competitor["competitor_id"]
            else:
                competitor_id = add_competitor(
                    competitor.strip(),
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

            st.success("Event successfully saved to SQLite database!")
# Strategic Analysis
elif page == "Strategic Analysis":

    st.header("Strategic Analysis")

    events = get_all_events()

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

# Company Response
elif page == "Company Response":

    st.header("Record Company Response")

    events = get_all_events()

    if not events:
        st.warning("Add a competitor event first.")

    else:
        index = st.selectbox(
            "Related Event",
            range(len(events)),
            format_func=lambda i: (
                events[i]["competitor"] + " — "
                + events[i]["description"]
            )
        )

        decision = st.selectbox(
            "Strategic Decision",
            ["Respond", "Monitor", "No Action"]
        )

        reason = st.text_area("Reason for Decision")
        outcome = st.text_area("Recorded Outcome (if known)")

        if st.button("Save Response"):

            event_id = events[index]["event_id"]

            response_id = add_response(
                event_id,
                decision,
                reason
            )

            if outcome.strip():
                add_outcome(
                    response_id,
                    "business_outcome",
                    outcome,
                    "fictional_demo"
                )

            st.success("Company response saved to SQLite!")
