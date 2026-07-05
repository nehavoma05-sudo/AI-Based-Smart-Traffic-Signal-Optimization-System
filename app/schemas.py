from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class TrafficDataCreate(BaseModel):
    road_id: str
    image_path: str
    vehicle_count: int
    queue_length: int
    waiting_time: float
    congestion_score: float = 0.0
    accident_flag: bool = False
    emergency_vehicle: bool = False


class TrafficDataResponse(TrafficDataCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SignalDecisionResponse(BaseModel):
    id: int
    selected_road: str
    green_time: int
    congestion_score: float
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SignalStateResponse(BaseModel):
    id: int
    active_road: Optional[str]
    green_time: int
    time_remaining: int
    is_running: bool
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SnapshotInfo(BaseModel):
    road_id: str
    image_path: str
    expected_vehicle_count: int
    expected_queue_length: int


class SnapshotGenerateResponse(BaseModel):
    message: str
    snapshots: list[SnapshotInfo]


class NextCycleResponse(BaseModel):
    selected_road: str
    green_time: int
    congestion_score: float
    traffic_data: list[TrafficDataResponse]


class DashboardResponse(BaseModel):
    traffic_data: list[TrafficDataResponse]
    signal_state: SignalStateResponse
    latest_signal_decision: Optional[SignalDecisionResponse]
    snapshot_image_paths: dict[str, str]
