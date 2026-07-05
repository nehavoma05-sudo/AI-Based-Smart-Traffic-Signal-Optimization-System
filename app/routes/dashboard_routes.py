from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.services.snapshot_generator import ROADS, get_snapshot_path

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/live", response_model=schemas.DashboardResponse)
def get_live_dashboard(db: Session = Depends(get_db)):
    traffic_data = []
    snapshot_image_paths = {}
    for road_id in ROADS:
        row = crud.get_latest_traffic_by_road(db, road_id)
        if row:
            traffic_data.append(row)
        snapshot_image_paths[road_id] = get_snapshot_path(road_id)

    return {
        "traffic_data": traffic_data,
        "signal_state": crud.get_or_create_signal_state(db),
        "latest_signal_decision": crud.get_latest_signal_decision(db),
        "snapshot_image_paths": snapshot_image_paths,
    }
