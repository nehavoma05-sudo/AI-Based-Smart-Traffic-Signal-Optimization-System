from fastapi import FastAPI

from app.database import Base, engine
from app.routes import dashboard_routes, signal_routes, snapshot_routes, traffic_routes
from fastapi.staticfiles import StaticFiles
from app.services.snapshot_generator import SNAPSHOT_DIR

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Based Dynamic Traffic Signal System",
    description="FastAPI backend for YOLO-assisted snapshot-based traffic signal control.",
    version="1.0.0",
)
app.mount("/snapshots", StaticFiles(directory=str(SNAPSHOT_DIR)), name="snapshots")
app.include_router(snapshot_routes.router)
app.include_router(traffic_routes.router)
app.include_router(signal_routes.router)
app.include_router(dashboard_routes.router)


@app.get("/")
def health_check():
    return {"message": "AI-Based Dynamic Traffic Signal System API is running"}
