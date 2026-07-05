from pathlib import Path

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.services.congestion_service import calculate_congestion_score
from app.services.snapshot_generator import ROADS, generate_all_snapshots, get_snapshot_path
from app.services.yolo_detection_service import analyze_snapshot

router = APIRouter(prefix="/snapshots", tags=["snapshots"])


@router.post("/generate", response_model=schemas.SnapshotGenerateResponse)
def generate_snapshots():
    snapshots = generate_all_snapshots()
    return {"message": "Snapshots generated successfully", "snapshots": snapshots}


@router.post("/analyze", response_model=list[schemas.TrafficDataResponse])
def analyze_snapshots(db: Session = Depends(get_db)):
    for road_id in ROADS:
        if not Path(get_snapshot_path(road_id)).exists():
            generate_all_snapshots()
            break

    rows = []
    for road_id in ROADS:
        detection = analyze_snapshot(get_snapshot_path(road_id), road_id)
        score = calculate_congestion_score(
            detection["vehicle_count"],
            detection["queue_length"],
            detection["accident_flag"],
            detection["emergency_vehicle"],
        )
        payload = schemas.TrafficDataCreate(**detection, congestion_score=score)
        rows.append(crud.update_traffic_data_by_road(db, payload))
    return rows
