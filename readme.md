# HealthTrack – Patient Symptom Tracker

HealthTrack is a patient symptom tracking application that allows users to record symptoms, monitor their severity, and review patient-specific symptom history through an interactive dashboard.

## Features

- Record patient symptoms with a severity level from 1 to 10.
- Automatically generate timestamps for symptom entries.
- Maintain multiple symptom records for each patient.
- Retrieve patient-specific symptom history.
- Display symptom records in an interactive dashboard.
- Filter symptom history by symptom description.
- Visualize symptom severity trends over time.
- Delete individual symptom records.
- Validate user input through the backend API.
- Display dashboard metrics, including total entries and unique symptoms.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| Frontend | Streamlit |
| Data Processing | Pandas |
| Data Visualization | Plotly |
| Testing | Pytest |
| API Testing | HTTPX |

## Project Structure

```text
HealthTrack/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   │
│   └── routes/
│       ├── __init__.py
│       └── symptoms.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_symptoms.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Chakkasandeep/HealthTrack-
cd HealthTrack
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Application

HealthTrack uses a separate backend API and frontend dashboard.

### 1. Start the FastAPI backend

Open a terminal from the project root:

```powershell
uvicorn backend.main:app --reload --reload-dir backend
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 2. Access API documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

FastAPI provides interactive API documentation for testing the available endpoints.

### 3. Start the Streamlit frontend

Open a second terminal from the project root, activate the virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

The dashboard will be available at:

```text
http://localhost:8501
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/symptoms` | Record a new symptom |
| GET | `/patients/{patient_id}/symptoms` | Retrieve patient symptom history |
| DELETE | `/symptoms/{symptom_id}` | Delete an individual symptom record |

### Record a Symptom

**POST** `/symptoms`

Example request:

```json
{
  "patient_id": "P101",
  "symptom_description": "Headache",
  "severity": 7
}
```

The backend validates the input, creates a new symptom record, and stores it in the SQLite database with an automatically generated timestamp.

### Retrieve Patient Symptom History

**GET** `/patients/P101/symptoms`

This endpoint retrieves symptom records associated with the specified patient ID in chronological order.

### Delete a Symptom Record

**DELETE** `/symptoms/{symptom_id}`

This endpoint deletes an individual symptom record using its unique record ID.

## Database Design

The application uses SQLite with SQLAlchemy ORM.

The `symptom_logs` table stores:

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| patient_id | String | Patient identifier |
| symptom_description | String | Recorded symptom |
| severity | Integer | Severity from 1 to 10 |
| timestamp | DateTime | Automatically generated timestamp |

Each symptom submission creates a separate database record, preserving the patient's symptom history instead of overwriting previous entries.

## Key Technical Decisions

### 1. SQLite for Database Storage

SQLite was selected because the application has a lightweight storage requirement and does not need a separate database server. It provides persistent local storage with minimal configuration.

### 2. SQLAlchemy ORM

SQLAlchemy was used to interact with SQLite through Python objects and queries instead of writing raw SQL throughout the application. Database operations are separated into the CRUD layer.

### 3. FastAPI for Backend Development

FastAPI handles symptom creation, retrieval, deletion, and input validation. Its automatic API documentation also makes endpoint testing easier.

### 4. Streamlit for Frontend Development

Streamlit was selected to build the dashboard quickly using Python. The frontend communicates with the backend through HTTP requests rather than accessing the database directly.

### 5. Pydantic for Input Validation

Pydantic schemas validate incoming symptom data, including required fields and the allowed severity range of 1 to 10.

### 6. Separate Symptom Records

Every symptom submission creates a new record. This preserves historical entries and makes it possible to track changes in symptom severity over time.

### 7. Automated Testing

Pytest and HTTPX are used to test backend API behavior and input validation independently of the frontend.

## Running Tests

Run the automated test suite from the project root:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python -m pytest -v
```

## Application Workflow

1. Enter a patient ID in the dashboard.
2. Enter a symptom description.
3. Select the symptom severity from 1 to 10.
4. Submit the symptom record.
5. The frontend sends the information to the FastAPI backend.
6. The backend validates and stores the record in SQLite.
7. The dashboard retrieves and displays the patient's symptom history.
8. Users can filter symptom records and visualize severity trends.
9. Individual symptom records can be deleted through the dashboard.

## AI Usage

**AI Tool Used: ChatGPT (OpenAI) & Cursor**

ChatGPT was used as a development assistance tool during the implementation of HealthTrack.

The areas where AI assistance was used include:

- **Code Assistance:** Helped with writing and structuring Python code for the FastAPI backend, Streamlit frontend, database operations, and API integration.
- **Syntax and Debugging Assistance:** Helped identify and resolve Python syntax issues, import errors, and development environment configuration problems encountered during implementation.
- **Documentation:** Assisted in organizing the README and preparing installation, execution, and project documentation.

**Verification and Personal Contribution:**

The suggested code and explanations were reviewed and adapted during implementation. The application was run locally to check frontend and backend integration, symptom submission, patient-specific history retrieval, and dashboard functionality. Development issues were investigated and addressed during testing. The implementation and final behavior were checked against the project requirements.

AI assistance was used for guidance and development support; the project implementation was reviewed and tested by the developer.

## Future Enhancements

- Exportable patient symptom reports.
- Additional symptom analytics.
- Improved dashboard functionality.
