import threading
import time

from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import SessionLocal
from app.services.congestion_service import calculate_congestion_score, calculate_green_time
from app.services.snapshot_generator import (
    ROADS,
    generate_all_snapshots,
    get_snapshot_path,
    simulate_cleared_road,
)
from app.services.yolo_detection_service import analyze_snapshot


class SignalController:
    def __init__(self):
        self._lock = threading.Lock()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

    def _analyze_all_roads(self, db: Session) -> list:
        traffic_rows = []
        for road_id in ROADS:
            image_path = get_snapshot_path(road_id)
            detection = analyze_snapshot(image_path, road_id)
            score = calculate_congestion_score(
                detection["vehicle_count"],
                detection["queue_length"],
                detection["accident_flag"],
                detection["emergency_vehicle"],
            )
            payload = schemas.TrafficDataCreate(**detection, congestion_score=score)
            traffic_rows.append(crud.update_traffic_data_by_road(db, payload))
        return traffic_rows

    def run_one_cycle(self, db: Session, regenerate_snapshots: bool = True) -> dict:
        if regenerate_snapshots:
            generate_all_snapshots()

        traffic_rows = self._analyze_all_roads(db)
        selected = max(
            traffic_rows,
            key=lambda row: (bool(row.emergency_vehicle), float(row.congestion_score), int(row.queue_length)),
        )
        green_time = calculate_green_time(selected.congestion_score, selected.emergency_vehicle)
        decision = crud.create_signal_decision(
            db,
            selected_road=selected.road_id,
            green_time=green_time,
            congestion_score=selected.congestion_score,
            status="GREEN_ASSIGNED",
        )
        crud.update_signal_state(
            db,
            active_road=selected.road_id,
            green_time=green_time,
            time_remaining=green_time,
        )
        return {
            "selected_road": selected.road_id,
            "green_time": green_time,
            "congestion_score": selected.congestion_score,
            "traffic_data": traffic_rows,
            "decision": decision,
        }

    def start(self) -> bool:
        with self._lock:
            if self._thread and self._thread.is_alive():
                return False
            self._stop_event.clear()
            self._thread = threading.Thread(target=self._loop, daemon=True)
            self._thread.start()
            return True

    def stop(self) -> None:
        self._stop_event.set()
        with SessionLocal() as db:
            crud.update_signal_state(db, is_running=False, time_remaining=0)

    def is_running(self) -> bool:
        return bool(self._thread and self._thread.is_alive() and not self._stop_event.is_set())

    def _loop(self) -> None:
        last_selected_road = None
        with SessionLocal() as db:
            crud.update_signal_state(db, is_running=True)

        while not self._stop_event.is_set():
            with SessionLocal() as db:
                if last_selected_road:
                    simulate_cleared_road(last_selected_road)
                    skip_roads = {last_selected_road}
                else:
                    skip_roads = set()
                generate_all_snapshots(skip_roads=skip_roads)
                result = self.run_one_cycle(db, regenerate_snapshots=False)
                green_time = int(result["green_time"])
                last_selected_road = result["selected_road"]
                crud.update_signal_state(
                    db,
                    active_road=last_selected_road,
                    green_time=green_time,
                    time_remaining=green_time,
                    is_running=True,
                )

            for remaining in range(green_time, -1, -1):
                if self._stop_event.is_set():
                    break
                with SessionLocal() as db:
                    crud.update_signal_state(db, time_remaining=remaining, is_running=True)
                time.sleep(1)

        with SessionLocal() as db:
            crud.update_signal_state(db, is_running=False, time_remaining=0)


controller = SignalController()
