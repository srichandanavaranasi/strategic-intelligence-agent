# Member 3 – AI Analysis Module

## What this contribution contains
- `backend/prompts.py`: analysis system prompt and prompt builder.
- `backend/analysis_engine.py`: SQLite history retrieval, Hindsight adapter call,
  impact assessment, and three strategic options.
- `backend/ai_analysis.py`: simple public import for the analysis function.
- `backend/hindsight/memory.py`: honest adapter boundary for Hindsight.
- `tests/test_ai_analysis.py`: basic unit tests.

## Current integration status
The supplied repository showed placeholder Hindsight functions and no configured
Hindsight endpoint, SDK, credentials, or verified API contract. Therefore the
adapter does NOT claim to store or retrieve data from Hindsight yet. SQLite
history is used as available historical context. Connect the official Hindsight
client in `backend/hindsight/memory.py` only after the team provides its setup
details and confirms the API/SDK version.

No LLM API is called by default. Without an API key or an approved hosted model
endpoint, the module runs a transparent rule-based demo. To use an LLM, pass a
callable to `analyse_event(event, competitor_id, llm_callable=...)` that accepts
`(system_prompt, user_prompt)` and returns text.

## Example use
```python
from backend.database import get_all_events
from backend.analysis_engine import analyse_event

events = get_all_events()
event = events[0]
# Resolve competitor_id from the event's stored competitor record.
result = analyse_event(event, competitor_id=1)
print(result)
```

## Run tests from repository root
```bash
python -m unittest discover -s tests -v
```

## Streamlit integration
In `app.py`, replace the current mock analysis section with an import:
```python
from backend.analysis_engine import analyse_event
```
The current `get_all_events()` query returns the competitor name but not
`competitor_id`. For reliable analysis, update that query to also select
`events.competitor_id`, then call:
```python
result = analyse_event(event, event["competitor_id"])
st.json(result["impact_assessment"])
for option in result["strategic_options"]:
    st.subheader(option["option"])
    st.write(option["rationale"])
    st.write("Benefits:", option["benefits"])
    st.write("Risks:", option["risks"])
    st.write("Next step:", option["next_step"])
```
Only use this display snippet when `result` is from the rule-based fallback.
For LLM mode, display `result["llm_response"]` or parse a defined structured
response format first.
