
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class RoadData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    road_id: str
    vehicle_count: int | None = Field(default=None, ge=0)
    queue_count: int | None = Field(default=None, ge=0)
    average_wait_seconds: float | None = Field(default=None, ge=0)
    traffic_flow_per_minute: float | None = Field(default=None, ge=0)
    road_occupancy_percent: float | None = Field(
        default=None, ge=0, le=100
    )
    downstream_blocked: bool | None = None
    data_valid: bool


class TrafficData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    session_id: str
    junction_id: str
    timestamp_s: float = Field(ge=0)
    data_valid: bool
    roads: list[RoadData]


class DecisionData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    session_id: str
    junction_id: str
    timestamp_s: float = Field(ge=0)
    plan_id: str
    status: Literal["adaptive", "advisory", "fallback"]
    validation_status: Literal["passed", "failed", "pending"]
    fallback_required: bool
    reason: str


class CameraData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    camera_id: str
    status: Literal["online", "offline", "unknown"]


class HealthData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mode: Literal["simulation", "advisory"]
    cameras: list[CameraData]


class TrafficSnapshot(BaseModel):
    model_config = ConfigDict(extra="forbid")

    traffic: TrafficData
    decision: DecisionData
    health: HealthData
