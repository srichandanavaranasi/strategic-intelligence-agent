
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

from hindsight.memory import (
    store_memory,
    retrieve_memory,
    reflect_memory
)

# Initialize database
create_database()

# Page configuration
st.set_page_config(
    page_title="Strategic Intelligence Agent",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Strategic Intelligence Agent")
st.caption("AI-Powered Competitive Intelligence")

st.info("Prototype mode — sample data and AI-assisted strategic analysis")

# Sidebar navigation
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


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.header("Overview")

    events = get_all_events()

    competitors = {
        event["competitor"] for event in events
    }

    col1, col2, col3 = st.columns(3)

    col1.metric("Competitors", len(competitors))
    col2.metric("Total Events", len(events))
    col3.metric("Memory Status", "Connected")

    st.subheader("Recent Competitor Activities")

    if events:
        st.dataframe(
            pd.DataFrame(events),
            use_container_width=True
        )
    else:
        st.info("No competitor events added yet.")


# --------------------------------------------------
# ADD COMPETITOR EVENT
# --------------------------------------------------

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
            st.error("Please enter the competitor name and description.")

        elif evidence_status == "verified" and not source_url.strip():
            st.error("Please provide an evidence source.")

        else:

            existing_competitor = get_competitor_by_name(
                competitor.strip()
            )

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

            try:
                add_event(event)

                memory_text = (
                    f"Competitor: {competitor}. "
                    f"Event type: {event_type}. "
                    f"Description: {description}. "
                    f"Date: {event_date}. "
                    f"Evidence status: {evidence_status}. "
                    f"Source: {source_url or 'Not provided'}."
                )

                store_memory(memory_text)

                st.success(
                    "Event successfully saved to SQLite and Hindsight!"
                )

            except Exception as e:
                st.warning(
                    "There was a problem saving the event or its memory."
                )
                st.error(str(e))


# --------------------------------------------------
# STRATEGIC ANALYSIS
# --------------------------------------------------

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
                events[i]["competitor"]
                + " — "
                + events[i]["description"]
            )
        )

        event = events[index]

        st.write(event["description"])

        if st.button("Analyse Event"):

            try:
                memories = retrieve_memory(event["description"])

                st.subheader("Historical Intelligence Insight")

                if memories:

                    insight = reflect_memory(
                        f"Analyse this competitor event: "
                        f"{event['description']}. "
                        f"Consider these historical memories: "
                        f"{memories}. "
                        "Suggest strategic options and explain "
                        "the reasoning."
                    )

                    st.write(insight)

                else:
                    st.info(
                        "No historical memories found for this event yet."
                    )

            except Exception as e:

                st.error(
                    f"Historical analysis failed: {e}"
                )

            st.subheader("Potential Business Impact")

            if event["event_type"] == "pricing_change":

                st.write(
                    "Possible pricing pressure and increased competition."
                )

            elif event["event_type"] == "product_launch":

                st.write(
                    "Evaluate product differentiation and potential "
                    "market share impact."
                )

            elif event["event_type"] == "market_expansion":

                st.write(
                    "Evaluate changes in market competition and "
                    "customer reach."
                )

            else:

                st.write(
                    "Evaluate the event's relevance to our company's "
                    "strategy."
                )

            st.subheader("Strategic Options")

            st.write("**Respond:** Evaluate competitive action.")
            st.write("**Monitor:** Observe market reactions.")
            st.write("**No Action:** Maintain current strategy.")


# --------------------------------------------------
# HISTORICAL MEMORY
# --------------------------------------------------

elif page == "Historical Memory":

    st.header("Strategic Memory")

    query = st.text_input(
        "Ask about previous competitor activities"
    )

    if st.button("Recall Memory"):

        if not query.strip():

            st.warning("Please enter a question first.")

        else:

            try:
                memories = retrieve_memory(query)

                if memories:

                    st.subheader("Retrieved Historical Memories")

                    for memory in memories:
                        st.write("• " + memory)

                else:

                    st.info("No relevant memories found.")

            except Exception as e:

                st.error(f"Memory retrieval failed: {e}")

    with st.expander("Example fictional memory"):

        st.write("Competitor: AlphaTech")
        st.write("Event: Reduced price by 15%")
        st.write("Response: Introduced premium feature")
        st.write("Illustrative outcome: Trial sign-ups rose 12%")


# --------------------------------------------------
# COMPANY RESPONSE
# --------------------------------------------------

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
                events[i]["competitor"]
                + " — "
                + events[i]["description"]
            )
        )

        decision = st.selectbox(
            "Strategic Decision",
            ["Respond", "Monitor", "No Action"]
        )

        reason = st.text_area("Reason for Decision")

        outcome = st.text_area(
            "Recorded Outcome (if known)"
        )

        if st.button("Save Response"):

            try:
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

                response_memory = (
                    f"Company response to "
                    f"{events[index]['competitor']}: "
                    f"{events[index]['description']}. "
                    f"Decision: {decision}. "
                    f"Reason: {reason}. "
                    f"Recorded outcome: "
                    f"{outcome or 'Not yet known'}."
                )

                store_memory(response_memory)

                st.success(
                    "Company response saved to SQLite and Hindsight!"
                )

            except Exception as e:

                st.error(
                    f"Could not save the company response: {e}"
                )
