from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db
from app.services.signal_controller import controller

router = APIRouter(prefix="/signal", tags=["signal"])


@router.post("/next-cycle", response_model=schemas.NextCycleResponse)
def run_next_cycle(db: Session = Depends(get_db)):
    result = controller.run_one_cycle(db)
    return {
        "selected_road": result["selected_road"],
        "green_time": result["green_time"],
        "congestion_score": result["congestion_score"],
        "traffic_data": result["traffic_data"],
    }


@router.post("/start")
def start_signal_controller(db: Session = Depends(get_db)):
    started = controller.start()
    state = crud.update_signal_state(db, is_running=True) if started else crud.get_or_create_signal_state(db)
    return {
        "message": "Signal controller started" if started else "Signal controller is already running",
        "is_running": state.is_running or controller.is_running(),
    }


@router.post("/stop")
def stop_signal_controller(db: Session = Depends(get_db)):
    controller.stop()
    state = crud.update_signal_state(db, is_running=False, time_remaining=0)
    return {"message": "Signal controller stopped", "is_running": state.is_running}


@router.get("/status", response_model=schemas.SignalStateResponse)
def get_signal_status(db: Session = Depends(get_db)):
    state = crud.get_or_create_signal_state(db)
    if not controller.is_running() and state.is_running:
        state = crud.update_signal_state(db, is_running=False, time_remaining=0)
    return state
