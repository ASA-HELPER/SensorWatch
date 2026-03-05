from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime,timezone
from app.database import Base

class Sensor(Base):
    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    location = Column(String)
    status = Column(String, default="green")

class Reading(Base):
    __tablename__ = "readings"

    id = Column(Integer, primary_key=True)
    sensor_id = Column(Integer, ForeignKey("sensors.id"))
    temperature = Column(Float)
    pressure = Column(Float)
    flow_rate = Column(Float)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True)
    sensor_id = Column(Integer)
    metric = Column(String)
    value = Column(Float)
    severity = Column(String)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))