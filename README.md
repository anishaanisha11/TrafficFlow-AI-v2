# TrafficFlow AI – Backend

## Project Overview
TrafficFlow AI is a low-cost, edge AI-based autonomous traffic management system.

This backend is responsible for receiving, validating, storing and providing traffic data to the monitoring dashboard.

## Technologies Used
- Python 3.11
- FastAPI
- PostgreSQL
- Pydantic
- WebSocket
- Uvicorn

## Project Structure
```text
TrafficFlow-AI/
├── backend/
│   └── app/
│       ├── main.py
│       ├── mock_data.py
│       └── database.py
├── shared/
│   └── schemas.py
├── deployment/
├── .env
├── .gitignore
└── README.md
```

## How to Run

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Start the backend:

```powershell
uvicorn backend.app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check backend status |
| GET | `/api/v1/latest` | Get latest traffic data |
| GET | `/api/v1/history` | Retrieve traffic history |
| POST | `/api/v1/ingest` | Receive AI traffic data |
| WebSocket | `/ws/v1/live` | Receive live traffic updates |

## Database
PostgreSQL database: `trafficflow_db`

Table: `traffic_history`

## Current Development Status
- FastAPI backend implemented.
- PostgreSQL integration completed.
- Traffic data ingestion implemented.
- REST API testing completed.
- Input validation tested.
- WebSocket live updates tested.

## Developer Role
Member 6 – Backend, Cloud and Edge Deployment Engineer.
