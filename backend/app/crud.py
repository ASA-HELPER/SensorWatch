from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime,timezone
from .config import TEMP_THRESHOLD, PRESSURE_THRESHOLD, FLOW_THRESHOLD
from .websocket_manager import manager
import asyncio

def get_sensors(db: Session):
    return db.query(models.Sensor).all()


def get_sensor(db: Session, sensor_id: int):
    return db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()


def create_sensor(db: Session, sensor: schemas.SensorCreate):
    db_sensor = models.Sensor(
        name=sensor.name,
        location=sensor.location,
        status="green"
    )
    db.add(db_sensor)
    db.commit()
    db.refresh(db_sensor)
    return db_sensor


def create_reading(db: Session, reading: schemas.ReadingCreate):
    db_reading = models.Reading(
        sensor_id=reading.sensor_id,
        pressure=reading.pressure,
        temperature=reading.temperature,
        flow_rate=reading.flow_rate,
        timestamp=datetime.now(timezone.utc)
    )
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)

    # Alert logic
    if db_reading.temperature > TEMP_THRESHOLD:
        create_alert(db, reading.sensor_id, "temperature", db_reading.temperature,"critical")
        update_sensor_status(db, reading.sensor_id, "red")
    if db_reading.pressure > PRESSURE_THRESHOLD:
        create_alert(db, reading.sensor_id, "pressure", db_reading.pressure,"warning")
        update_sensor_status(db, reading.sensor_id, "red")
    if db_reading.flow_rate < FLOW_THRESHOLD:
        create_alert(db, reading.sensor_id, "flow_rate", db_reading.flow_rate,"critical")
        update_sensor_status(db, reading.sensor_id, "red")

    return db_reading


def get_readings(db: Session, sensor_id: int, from_time, to_time):
    return (
        db.query(models.Reading)
        .filter(models.Reading.sensor_id == sensor_id)
        .filter(models.Reading.timestamp >= from_time)
        .filter(models.Reading.timestamp <= to_time)
        .order_by(models.Reading.timestamp)
        .all()
    )


def create_alert(db: Session, sensor_id: int, metric: str, value: float,severity:str):
    alert = models.Alert(
        sensor_id=sensor_id,
        metric=metric,
        value=value,
        severity=severity,
        timestamp=datetime.now(timezone.utc)
    )
    db.add(alert)
    db.commit()
    db.refresh(alert)

    asyncio.create_task(
        manager.broadcast({
            "type": "alert",
            "sensor_id": sensor_id,
            "metric": metric,
            "value": value,
            "severity": severity,
            "timestamp": alert.timestamp.isoformat(),
            "id": alert.id
        })
    )

    return alert


def get_alerts(db: Session, limit: int = 10):
    return (
        db.query(models.Alert)
        .order_by(models.Alert.timestamp.desc())
        .limit(limit)
        .all()
    )


def update_sensor_status(db: Session, sensor_id: int, status: str):
    sensor = db.query(models.Sensor).filter(models.Sensor.id == sensor_id).first()
    if sensor:
        sensor.status = status
        db.commit()
        db.refresh(sensor)
    return sensor