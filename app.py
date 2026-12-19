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

from backend.analysis_engine import analyse_event

from backend.hindsight.memory import (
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
create_database()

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
    col3.metric("Memory Status", "Demo Mode")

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

        st.write("**Competitor:**", event["competitor"])
        st.write("**Event:**", event["description"])
        st.write("**Event Type:**", event["event_type"])
        st.write("**Evidence:**", event["evidence_status"])

        if st.button("Analyse Event"):

            try:
                result = analyse_event(
                    event,
                    event["competitor_id"]
                )

                st.success("Analysis completed!")

                st.subheader("Potential Business Impact")

                impact = result["impact_assessment"]

                st.write(impact["summary"])

                st.write("**Risks**")
                for risk in impact["risks"]:
                    st.write("- ", risk)

                st.write("**Opportunities**")
                for opportunity in impact["opportunities"]:
                    st.write("- ", opportunity)

                st.write("**Confidence:**", impact["confidence"])

                st.subheader("Historical Context")

                history = result["historical_context"]

                st.write(history["sqlite_history"])

                st.write(
                    "**Hindsight Status:**",
                    history["hindsight_status"]
                )

                st.subheader("Strategic Options")

                for option in result["strategic_options"]:
                    with st.expander(option["option"]):
                        st.write("**Rationale:**", option["rationale"])
                        st.write("**Benefits:**", option["benefits"])
                        st.write("**Risks:**", option["risks"])
                        st.write("**Next Step:**", option["next_step"])

                st.info(result["disclaimer"])

            except Exception as e:
                st.error(f"Analysis failed: {e}")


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
                from backend.hindsight.memory import (
                    retrieve_memory,
                    hindsight_status
                )

                memories = retrieve_memory(query)

                st.subheader("Memory Service Status")
                st.write(hindsight_status())

                if memories:

                    st.subheader("Retrieved Historical Memories")

                    for memory in memories:
                        st.write("• " + str(memory))

                else:

                    st.info(
                        "No stored Hindsight memories are currently available."
                    )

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

            if not reason.strip():

                st.warning("Please enter a reason for the decision.")

            else:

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

                    memory_status = store_memory(response_memory)

                    st.success(
                        "Company response and outcome saved to SQLite!"
                    )

                    st.info(
                        "Hindsight memory status: "
                        + str(memory_status)
                    )

                except Exception as e:

                    st.error(
                        f"Could not save the company response: {e}"
                    )
