from fastapi import APIRouter,Query
from datetime import datetime
from typing import Optional
from ..database import SessionLocal
from ..models import Reading

router = APIRouter()

@router.get("/readings")
def get_readings(
    sensor_id: Optional[int] = None,
    limit: int = 100,
    from_time: Optional[datetime] = Query(None, alias="from"),
    to_time: Optional[datetime] = Query(None, alias="to")
):

    db = SessionLocal()

    query = db.query(Reading)

    if sensor_id is not None:
        query = query.filter(Reading.sensor_id == sensor_id)

    if from_time is not None:
        query = query.filter(Reading.timestamp >= from_time)

    if to_time is not None:
        query = query.filter(Reading.timestamp <= to_time)

    readings = (
        query
        .order_by(Reading.timestamp.desc())
        .limit(limit)
        .all()
    )

    db.close()

    return readings