from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String

from app.database import Base


class TrafficData(Base):
    __tablename__ = "traffic_data"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    road_id = Column(String(20), index=True, nullable=False)
    image_path = Column(String(255), nullable=False)
    vehicle_count = Column(Integer, nullable=False, default=0)
    queue_length = Column(Integer, nullable=False, default=0)
    waiting_time = Column(Float, nullable=False, default=0.0)
    congestion_score = Column(Float, nullable=False, default=0.0)
    accident_flag = Column(Boolean, nullable=False, default=False)
    emergency_vehicle = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


class SignalDecision(Base):
    __tablename__ = "signal_decisions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    selected_road = Column(String(20), nullable=False)
    green_time = Column(Integer, nullable=False)
    congestion_score = Column(Float, nullable=False)
    status = Column(String(30), nullable=False, default="COMPLETED")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)


class SignalState(Base):
    __tablename__ = "signal_state"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    active_road = Column(String(20), nullable=True)
    green_time = Column(Integer, nullable=False, default=0)
    time_remaining = Column(Integer, nullable=False, default=0)
    is_running = Column(Boolean, nullable=False, default=False)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)
