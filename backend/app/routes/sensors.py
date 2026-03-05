from fastapi import APIRouter
from ..database import SessionLocal
from ..models import Sensor

router = APIRouter()

@router.get("/sensors")
def get_sensors():

    db = SessionLocal()

    sensors = db.query(Sensor).all()

    db.close()

    return sensors