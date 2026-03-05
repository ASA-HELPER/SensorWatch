from fastapi import APIRouter
from ..database import SessionLocal
from ..models import Alert

router = APIRouter()

@router.get("/alerts")
def get_alerts():

    db = SessionLocal()

    alerts = (
        db.query(Alert)
        .order_by(Alert.timestamp.desc())
        .limit(10)
        .all()
    )

    db.close()

    return alerts