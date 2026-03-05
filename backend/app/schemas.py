from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class SensorBase(BaseModel):
    name: str
    location: Optional[str] = None


class SensorCreate(SensorBase):
    pass


class Sensor(SensorBase):
    id: int
    status: str

    class Config:
        orm_mode = True


class ReadingBase(BaseModel):
    sensor_id: int
    pressure: float
    temperature: float
    flow_rate: float


class ReadingCreate(ReadingBase):
    pass


class Reading(ReadingBase):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True


class Alert(BaseModel):
    id: int
    sensor_id: int
    metric: str
    severity:str
    value: float
    timestamp: datetime

    class Config:
        orm_mode = True