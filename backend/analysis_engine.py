"""Impact assessment and strategic-option generation."""
from .database import get_history
from .prompts import SYSTEM_PROMPT, build_analysis_prompt
from .hindsight.memory import retrieve_memory, hindsight_status


def _history_summary(history):
    if not history:
        return "No previous records were found for this competitor."
    lines = []
    for row in history:
        lines.append(
            f"Event: {row.get('event_type')} - {row.get('description')}; "
            f"Decision: {row.get('decision') or 'not recorded'}; "
            f"Outcome: {row.get('result') or 'not recorded'}; "
            f"Evidence: {row.get('evidence_status') or 'unknown'}"
        )
    return "\n".join(lines)


def _fallback_analysis(event, history, hindsight_memories):
    """Transparent rule-based demo when no LLM API is configured."""
    event_type = (event.get("event_type") or "").lower()
    description = event.get("description") or "No event description supplied."
    evidence = event.get("evidence_status", "unknown")
    past = _history_summary(history)

    if event_type == "pricing_change":
        risks = ["Possible pricing pressure and customer churn."]
        opportunities = ["Review customer needs and communicate product value."]
        impact = "A competitor pricing change may affect price-sensitive customers. The actual effect is unknown."
    elif event_type == "product_launch":
        risks = ["The new product may increase competitive pressure."]
        opportunities = ["Compare its features with the company's current offering."]
        impact = "A competitor product launch may change customer expectations. Market impact needs validation."
    elif event_type in ("market_expansion", "service_expansion"):
        risks = ["The competitor may gain reach in a new segment or region."]
        opportunities = ["Assess unmet customer needs and partnership possibilities."]
        impact = "Expansion may change the competitive landscape; scale and customer response are not yet known."
    else:
        risks = ["The event may affect competitive positioning; more information is needed."]
        opportunities = ["Monitor customer and market signals for potential openings."]
        impact = "The business impact cannot be determined from the event description alone."

    return {
        "mode": "rule_based_demo",
        "event": description,
        "evidence_status": evidence,
        "impact_assessment": {
            "summary": impact,
            "risks": risks,
            "opportunities": opportunities,
            "confidence": "Low – no live market data or LLM verification.",
        },
        "historical_context": {
            "sqlite_history": past,
            "hindsight_status": hindsight_status(),
            "hindsight_memories": hindsight_memories or [],
        },
        "strategic_options": [
            {
                "option": "Respond",
                "rationale": "Take a measured action if the event is verified and materially affects customers.",
                "benefits": "May protect customer value and competitive position.",
                "risks": "A premature response may consume resources or trigger an unnecessary price reaction.",
                "next_step": "Validate the event and assess customer exposure before acting.",
            },
            {
                "option": "Monitor",
                "rationale": "Gather more evidence and observe customer or market reactions.",
                "benefits": "Preserves flexibility while reducing uncertainty.",
                "risks": "A delayed response may allow a competitor advantage to grow.",
                "next_step": "Track reliable sources and define a review point.",
            },
            {
                "option": "No Action",
                "rationale": "Maintain the current strategy if the event is low-impact or not relevant.",
                "benefits": "Avoids unnecessary cost and distraction.",
                "risks": "The company may miss an emerging threat or opportunity.",
                "next_step": "Record why no action was selected and revisit if evidence changes.",
            },
        ],
        "disclaimer": "Demo analysis only. This is not an LLM-generated or verified business recommendation.",
    }


def analyse_event(event: dict, competitor_id: int, llm_callable=None) -> dict:
    """
    Analyse one event.
    llm_callable, when provided, must accept (system_prompt, user_prompt)
    and return a text response. No provider is assumed or called by default.
    """
    if not isinstance(event, dict):
        raise TypeError("event must be a dictionary")
    if not event.get("description"):
        raise ValueError("event must contain a description")
    if competitor_id is None:
        raise ValueError("competitor_id is required")

    history = get_history(competitor_id)
    query = f"{event.get('event_type', '')}: {event['description']}"
    memories = retrieve_memory(query)
    prompt = build_analysis_prompt(event, history, memories)

    if llm_callable is not None:
        response = llm_callable(SYSTEM_PROMPT, prompt)
        return {
            "mode": "llm",
            "system_prompt": SYSTEM_PROMPT,
            "prompt": prompt,
            "llm_response": response,
            "historical_context": {
                "sqlite_history": history,
                "hindsight_memories": memories,
            },
        }

    return _fallback_analysis(event, history, memories)
