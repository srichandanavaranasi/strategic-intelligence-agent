# TEST CASE DOCUMENTATION
## Strategic Intelligence Agent

### 1. Introduction

This document describes the test cases prepared for the Strategic Intelligence Agent, an AI-powered Competitive Intelligence and Strategic Decision Support System.

The purpose of testing is to verify the correctness of the implemented backend and database operations, identify potential errors and evaluate the application's current functionality.

The test cases are based on the project's existing Python source files, particularly `backend/database.py`, `test_database.py` and `backend_test.py`.

### 2. Testing Objectives

The main objectives of testing are:

- Verify successful database initialisation.
- Check the creation of all four database tables.
- Verify competitor information insertion.
- Verify competitor event insertion and retrieval.
- Check company response storage.
- Check business outcome storage.
- Verify retrieval of competitor history.
- Identify errors in database operations.
- Identify functionality that requires further integration.

### 3. Testing Environment

| Component | Technology |
|---|---|
| Programming Language | Python |
| Database | SQLite |
| Frontend Framework | Streamlit |
| Database Module | backend/database.py |
| Database Test File | test_database.py |
| Backend Test File | backend_test.py |
| Version Control | GitHub |

### 4. Test Cases

#### 4.1 Database Initialisation

| Test ID | TC01 |
|---|---|
| Test Scenario | Database initialisation |
| Test Procedure | Execute the `create_database()` function. |
| Expected Result | The SQLite database is created and the four required tables are initialised. |
| Related File | backend/database.py |

#### 4.2 Database Table Creation

| Test ID | TC02 |
|---|---|
| Test Scenario | Verify database table creation |
| Test Procedure | Check whether competitors, events, responses and outcomes tables exist. |
| Expected Result | All four tables are available in the database. |
| Related File | backend/database.py |

#### 4.3 Competitor Information Insertion

| Test ID | TC03 |
|---|---|
| Test Scenario | Add competitor information |
| Test Input | AlphaTech, SaaS, https://alphatech.example |
| Test Procedure | Execute the `add_competitor()` function. |
| Expected Result | Competitor information is inserted and a competitor ID is returned. |
| Related File | backend/database.py |

#### 4.4 Competitor Event Insertion

| Test ID | TC04 |
|---|---|
| Test Scenario | Add a competitor event |
| Test Input | AlphaTech introduced a pricing change. |
| Test Procedure | Execute the `add_event()` function with competitor and event details. |
| Expected Result | Event information is stored and an event ID is returned. |
| Related File | backend/database.py |

#### 4.5 Competitor Event Retrieval

| Test ID | TC05 |
|---|---|
| Test Scenario | Retrieve competitor events |
| Test Procedure | Execute `get_events()` using the corresponding competitor ID. |
| Expected Result | Events associated with the selected competitor are retrieved. |
| Related File | backend/database.py |

#### 4.6 Company Response Insertion

| Test ID | TC06 |
|---|---|
| Test Scenario | Record a company response |
| Test Input | Decision: Monitor. Reason: Observe customer and market reaction. |
| Test Procedure | Execute the `add_response()` function using the event ID and response details. |
| Expected Result | Company response information is stored and a response ID is returned. |
| Related File | backend/database.py |

#### 4.7 Business Outcome Insertion

| Test ID | TC07 |
|---|---|
| Test Scenario | Record a business outcome |
| Test Input | Metric: Customer retention. Result: Retention remained stable in the demo. |
| Test Procedure | Execute the `add_outcome()` function using the response ID and outcome details. |
| Expected Result | Business outcome information is stored and an outcome ID is returned. |
| Related File | backend/database.py |

#### 4.8 Competitor History Retrieval

| Test ID | TC08 |
|---|---|
| Test Scenario | Retrieve complete competitor history |
| Test Procedure | Execute the `get_history()` function using the competitor ID. |
| Expected Result | Relevant competitor events, company responses and recorded outcomes are retrieved through database joins. |
| Related File | backend/database.py |

#### 4.9 Database Connection and Error Handling

| Test ID | TC09 |
|---|---|
| Test Scenario | Verify database connection handling |
| Test Procedure | Check database connection and execute database operations. |
| Expected Result | A valid connection allows database operations to execute. Database errors should be handled appropriately. |
| Related File | backend/database.py |

#### 4.10 Invalid or Missing Input

| Test ID | TC10 |
|---|---|
| Test Scenario | Check handling of invalid or missing information |
| Test Procedure | Attempt database operations with missing or invalid input values. |
| Expected Result | Invalid information should not result in incorrect business records. Any unhandled errors should be identified. |
| Related File | backend/database.py |

### 5. Existing Testing Scripts

The project contains two testing scripts.

**5.1 test_database.py**

This script demonstrates database functionality by:

- Initialising the database.
- Adding AlphaTech and BetaCloud as fictional competitors.
- Adding competitor events.
- Recording a company response.
- Recording a business outcome.
- Retrieving competitor events.
- Retrieving competitor history.

**5.2 backend_test.py**

This script demonstrates backend integration by:

- Initialising the database.
- Adding fictional competitor records.
- Adding multiple competitor events.
- Recording strategic responses.
- Recording business outcomes.
- Retrieving competitor events and historical records.

These scripts provide demonstration and smoke-test coverage of the backend operations. Their printed output should be checked during execution.

### 6. Testing Limitations

The following functionality requires additional implementation or verification:

- Hindsight memory storage and retrieval cannot currently be verified because the memory functions contain placeholder implementations.
- AI-based competitor analysis requires implementation and integration verification.
- Automated input-validation and error-handling tests require additional test coverage.
- Complete frontend-to-backend integration requires further verification.

### 7. Test Execution Status

The test cases in this document describe the expected behaviour of the application.

The actual execution status must be recorded after running the testing scripts.

All executed tests are marked as passed after confirming their terminal output.

### 8. Conclusion

The test cases provide a structured approach to checking the Strategic Intelligence Agent's implemented database and backend functionality.

They cover database initialisation, competitor management, event storage, company responses, business outcomes and historical information retrieval.

The testing process helps identify implementation errors and establish the reliability of the current prototype while highlighting components that require further integration.
