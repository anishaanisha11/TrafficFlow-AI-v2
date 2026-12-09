
import asyncio
from collections import deque
from contextlib import asynccontextmanager

from fastapi import (
    FastAPI,
    WebSocket,
    WebSocketDisconnect,
    Query,
    HTTPException
)

from backend.app.mock_data import generate_mock_data
from backend.app.database import save_traffic_data, get_traffic_history
from shared.schemas import TrafficSnapshot


async def mock_generator(app: FastAPI):
    counter = 0

    while True:
        await asyncio.sleep(2)

        if app.state.data_source == "ai":
            continue

        counter += 1
        snapshot = generate_mock_data(counter)

        app.state.latest_snapshot = snapshot
        app.state.history.append(snapshot)

        try:
            await asyncio.to_thread(save_traffic_data, snapshot)
            print("Traffic data saved to PostgreSQL!")

        except Exception as error:
            print("Database save failed:", error)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.history = deque(maxlen=500)
    app.state.data_source = "simulation"

    initial_data = generate_mock_data(0)
    app.state.latest_snapshot = initial_data
    app.state.history.append(initial_data)

    try:
        await asyncio.to_thread(save_traffic_data, initial_data)
        print("Initial traffic data saved!")

    except Exception as error:
        print("Initial database save failed:", error)

    task = asyncio.create_task(mock_generator(app))

    yield

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="TrafficFlow AI Backend",
    description="Local AI Traffic Monitoring System",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/health")
def health_check():
    return {
        "status": "running",
        "mode": app.state.data_source
    }


@app.get("/api/v1/latest")
def get_latest():
    return app.state.latest_snapshot


@app.get("/api/v1/history")
def get_history(limit: int = Query(default=100, ge=1, le=500)):
    try:
        return get_traffic_history(limit)

    except Exception as error:
        print("History retrieval failed:", error)

        raise HTTPException(
            status_code=503,
            detail="Unable to retrieve traffic history from PostgreSQL"
        )


@app.post("/api/v1/ingest")
def ingest_traffic_data(snapshot: TrafficSnapshot):
    try:
        save_traffic_data(snapshot)

        app.state.latest_snapshot = snapshot
        app.state.history.append(snapshot)
        app.state.data_source = "ai"

        print("AI traffic data received and saved!")

        return {
            "status": "success",
            "message": "AI traffic data received and saved to PostgreSQL",
            "junction_id": snapshot.traffic.junction_id,
            "mode": "ai"
        }

    except Exception as error:
        print("AI data ingestion failed:", error)

        raise HTTPException(
            status_code=503,
            detail="Unable to save incoming traffic data"
        )


@app.websocket("/ws/v1/live")
async def live_updates(websocket: WebSocket):
    await websocket.accept()

    try:
        while True:
            snapshot = app.state.latest_snapshot

            await websocket.send_json(
                snapshot.model_dump(mode="json")
            )

            await asyncio.sleep(2)

    except WebSocketDisconnect:
        print("Dashboard disconnected")

