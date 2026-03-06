from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

from .database import engine
from .models import Base

from .routes import sensors, readings, alerts, websocket
from .simulator import start_simulation

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(sensors.router)
app.include_router(readings.router)
app.include_router(alerts.router)
app.include_router(websocket.router)

@app.on_event("startup")
async def startup():
    asyncio.create_task(start_simulation())