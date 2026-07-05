from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.services.snapshot_generator import ROADS

router = APIRouter(prefix="/traffic", tags=["traffic"])


@router.get("/latest", response_model=list[schemas.TrafficDataResponse])
def get_latest_traffic(db: Session = Depends(get_db)):
    rows = []
    for road_id in ROADS:
        row = crud.get_latest_traffic_by_road(db, road_id)
        if row:
            rows.append(row)
    return rows
