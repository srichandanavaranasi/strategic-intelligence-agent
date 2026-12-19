# Strategic Intelligence Agent

An AI-powered Competitive Intelligence Agent that tracks competitor activities, remembers strategic decisions and outcomes, and generates evidence-based business recommendations using long-term memory.

## 1. Project Overview

The Strategic Intelligence Agent is designed to help businesses monitor competitor activities, understand market changes, record strategic decisions, and evaluate their outcomes.

It combines competitive intelligence, AI-powered analysis, structured historical records, and long-term memory to support better strategic decision-making.

## 2. Why This Project?

Businesses constantly face changes in competitor pricing, product launches, marketing campaigns, partnerships, and market strategies.

However, simply collecting competitor information is not enough. Businesses also need to understand the potential impact of these activities, remember previous strategic decisions, and evaluate whether their responses were successful.

The Strategic Intelligence Agent aims to bridge this gap by combining competitive intelligence, AI-powered analysis, structured historical records, and long-term memory.

## 3. How It Works

1. **Track:** Add competitors and record their activities.
2. **Analyse:** Examine competitor events and identify potential business implications.
3. **Decide:** Record the company's strategic response and reasoning.
4. **Remember:** Store important decisions and historical context using structured storage and Hindsight.
5. **Evaluate:** Record outcomes and use historical information to support future recommendations.

## 4. Example Use Case

Suppose a competitor launches a new product at a lower price.

The agent can:

- Record the competitor's product launch.
- Analyse its potential impact on the company's market position.
- Help explore possible responses, such as pricing adjustments or product differentiation.
- Store the company's chosen strategy and reasoning.
- Track the outcome of that decision.
- Use historical context to inform future strategic recommendations.

## 5. Key Features

- **Competitor Tracking:** Add and manage competitor information.
- **Event Management:** Record competitor activities, descriptions, dates, sources, and evidence status.
- **Strategic Analysis:** Examine competitor events and explore potential business impacts.
- **Company Responses:** Record strategic decisions and their reasoning.
- **Outcome Tracking:** Store the results of strategic decisions.
- **Historical Records:** Maintain structured records of competitor activities, decisions, and outcomes.
- **Long-Term Memory:** Use Hindsight to retain relevant strategic context for future analysis.

## 6. Role of Hindsight

Hindsight provides long-term memory capabilities to the agent.

It is intended to help the system retain important strategic context, including previous decisions, competitor activities, business reasoning, and outcomes.

This allows future analyses to consider historical information rather than treating every competitor event as an isolated incident.

## 7. Technologies Used

- **Python:** Core application and backend development.
- **Streamlit:** Interactive web application interface.
- **SQLite:** Structured database for persistent storage.
- **Pandas:** Data handling and presentation.
- **AI Integration:** Competitor analysis and strategic recommendations.
- **Hindsight:** Long-term memory capabilities.

## 8. Project Structure

```text
strategic-intelligence-agent/
│
├── app.py
│
├── backend/
│   ├── database.py
│   └── __init__.py
│
├── hindsight/
│
├── backend_test.py
├── test_database.py
├── architecture.md
├── README.md
└── .gitignore
```

## 9. Database Structure

The application uses SQLite for structured data storage.

It contains four main tables:

| Table | Purpose |
|---|---|
| competitors | Stores competitor information |
| events | Stores competitor activities and events |
| responses | Stores company decisions and reasoning |
| outcomes | Stores the results of strategic decisions |

The tables use primary keys and foreign keys to maintain relationships between competitors, events, responses, and outcomes.

The database is automatically created when the application starts.

## 10. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/srichandanavaranasi/strategic-intelligence-agent.git
```

### Step 2: Navigate to the Project Folder

```bash
cd strategic-intelligence-agent
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Install Dependencies

```bash
python -m pip install streamlit pandas
```

## 11. Running the Application

Start the Streamlit application using:

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## 12. Backend Testing

To test the database operations, run:

```bash
python backend_test.py
```

The test checks:

- Competitor insertion.
- Event insertion and retrieval.
- Company response storage.
- Outcome storage.
- Historical data retrieval.

A successful test displays:

`BACKEND INTEGRATION TEST PASSED!`

## 13. Data Storage

The application uses a local SQLite database named `strategic.db`.

The database file is excluded from Git using `.gitignore`. Each team member creates their own local database when running the application.

Sample records can be added through the application or backend test script.

## 14. Current Development Status

The project is currently under development.

- [x] Initial project structure
- [x] SQLite database design
- [x] Backend database operations
- [x] Backend integration testing
- [x] Streamlit interface integration with SQLite
- [ ] AI-powered competitor analysis
- [ ] Hindsight memory integration
- [ ] Context-aware strategic recommendations
- [ ] Outcome-based evaluation and learning

---

**Strategic Intelligence Agent**  
*Turning competitor information into strategic knowledge.*
