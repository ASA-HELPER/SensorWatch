import random
import asyncio
from datetime import datetime,timezone
from app.database import SessionLocal
from app import crud, schemas
from app.models import Sensor
from app.websocket_manager import manager

def create_default_sensors():
    db = SessionLocal()
    if db.query(Sensor).count() == 0:
        for i in range(1, 6):
            db.add(Sensor(id=i, name=f"Sensor-{i}", location=f"Location-{i}", status="green"))
        db.commit()
    db.close()

async def start_simulation():
    create_default_sensors()
    sensors = [1,2,3,4,5]

    while True:

        db = SessionLocal()

        for sensor in sensors:

            temp = random.uniform(20, 40)
            pressure = random.uniform(90, 110)
            flow = random.uniform(10, 20)

            if random.random() < 0.05:
                temp += random.uniform(30,50)

            reading_data = schemas.ReadingCreate(
                sensor_id=sensor,
                temperature=temp,
                pressure=pressure,
                flow_rate=flow
            )

            # Use CRUD function
            reading = crud.create_reading(db, reading_data)

            print(f"[{datetime.now(timezone.utc)}] Sensor-{sensor} reading inserted: T={temp:.2f}, P={pressure:.2f}, F={flow:.2f}")
            await manager.broadcast({
                "type": "reading",
                "sensor_id": sensor,
                "temperature": temp,
                "pressure": pressure,
                "flow": flow,
                "timestamp": datetime.now(timezone.utc).isoformat()
            })

        db.close()

        await asyncio.sleep(2)