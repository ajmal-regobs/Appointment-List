from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from db import init_schema
from appointments import add_appointment, remove_appointment, list_appointments


class AppointmentIn(BaseModel):
    title: str
    scheduled_at: datetime
    notes: str | None = None


class AppointmentOut(BaseModel):
    id: int
    title: str
    scheduled_at: datetime
    notes: str | None
    created_at: datetime


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_schema()
    yield


app = FastAPI(title="Appointment List", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/appointments", response_model=list[AppointmentOut])
def get_appointments():
    return list_appointments()


@app.post("/appointments", response_model=AppointmentOut, status_code=201)
def create_appointment(payload: AppointmentIn):
    return add_appointment(payload.title, payload.scheduled_at, payload.notes)


@app.delete("/appointments/{appointment_id}", status_code=204)
def delete_appointment(appointment_id: int):
    if not remove_appointment(appointment_id):
        raise HTTPException(status_code=404, detail="Appointment not found")
