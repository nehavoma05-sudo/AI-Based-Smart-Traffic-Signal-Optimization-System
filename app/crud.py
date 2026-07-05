from datetime import datetime

from sqlalchemy.orm import Session

from app import models, schemas


def normalize_road_id(road_id: str) -> str:
    return road_id.strip().upper()


def create_traffic_data(db: Session, data: schemas.TrafficDataCreate) -> models.TrafficData:
    payload = data.model_dump()
    payload["road_id"] = normalize_road_id(payload["road_id"])
    row = models.TrafficData(**payload, created_at=datetime.utcnow())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def update_traffic_data_by_road(db: Session, data: schemas.TrafficDataCreate) -> models.TrafficData:
    road_id = normalize_road_id(data.road_id)
    row = (
        db.query(models.TrafficData)
        .filter(models.TrafficData.road_id == road_id)
        .order_by(models.TrafficData.created_at.desc(), models.TrafficData.id.desc())
        .first()
    )
    if row is None:
        return create_traffic_data(db, data)

    payload = data.model_dump()
    payload["road_id"] = road_id
    for key, value in payload.items():
        setattr(row, key, value)
    row.created_at = datetime.utcnow()
    db.commit()
    db.refresh(row)
    return row


def get_latest_traffic_by_road(db: Session, road_id: str) -> models.TrafficData | None:
    return (
        db.query(models.TrafficData)
        .filter(models.TrafficData.road_id == normalize_road_id(road_id))
        .order_by(models.TrafficData.created_at.desc(), models.TrafficData.id.desc())
        .first()
    )


def create_signal_decision(
    db: Session,
    selected_road: str,
    green_time: int,
    congestion_score: float,
    status: str = "COMPLETED",
) -> models.SignalDecision:
    row = models.SignalDecision(
        selected_road=normalize_road_id(selected_road),
        green_time=green_time,
        congestion_score=congestion_score,
        status=status,
        created_at=datetime.utcnow(),
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def get_latest_signal_decision(db: Session) -> models.SignalDecision | None:
    return (
        db.query(models.SignalDecision)
        .order_by(models.SignalDecision.created_at.desc(), models.SignalDecision.id.desc())
        .first()
    )


def get_or_create_signal_state(db: Session) -> models.SignalState:
    state = db.query(models.SignalState).order_by(models.SignalState.id.asc()).first()
    if state:
        return state
    state = models.SignalState(
        active_road=None,
        green_time=0,
        time_remaining=0,
        is_running=False,
        updated_at=datetime.utcnow(),
    )
    db.add(state)
    db.commit()
    db.refresh(state)
    return state


def update_signal_state(
    db: Session,
    active_road: str | None = None,
    green_time: int | None = None,
    time_remaining: int | None = None,
    is_running: bool | None = None,
) -> models.SignalState:
    state = get_or_create_signal_state(db)
    if active_road is not None:
        state.active_road = normalize_road_id(active_road)
    if green_time is not None:
        state.green_time = green_time
    if time_remaining is not None:
        state.time_remaining = time_remaining
    if is_running is not None:
        state.is_running = is_running
    state.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(state)
    return state
