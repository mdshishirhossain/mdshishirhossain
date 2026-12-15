"""Local room scheduling API with serialized conflict checks."""
import os
import sqlite3
from contextlib import closing, asynccontextmanager
from datetime import datetime, timezone, timedelta
from typing import Annotated, Self
from uuid import UUID

from fastapi import FastAPI, Header, HTTPException, Response
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, field_validator, model_validator


class Slot(BaseModel):
    model_config = ConfigDict(extra="forbid")
    room: str = Field(pattern=r"^[A-Z0-9-]{1,32}$")
    start: AwareDatetime
    end: AwareDatetime

    @field_validator("start", "end")
    @classmethod
    def to_utc(cls, value: datetime) -> datetime:
        try:
            return value.astimezone(timezone.utc)
        except OverflowError as exc:
            raise ValueError("Time outside UTC range") from exc

    @model_validator(mode="after")
    def check_window(self) -> Self:
        if not timedelta(0) < self.end - self.start <= timedelta(hours=8):
            raise ValueError("Duration must be positive and at most eight hours")
        return self


class Booking(Slot):
    id: int


SCHEMA = """
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    token TEXT UNIQUE NOT NULL,
    room TEXT NOT NULL,
    start TEXT NOT NULL,
    end TEXT NOT NULL,
    CHECK (start < end)
);
CREATE INDEX IF NOT EXISTS schedule ON bookings(room, start);
"""


def create_app(path: str) -> FastAPI:

    def connect():
        db = sqlite3.connect(path, timeout=5)
        db.row_factory = sqlite3.Row
        return db

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        with closing(connect()) as db:
            db.executescript(SCHEMA)
        yield

    api = FastAPI(title="RoomSlot", version="1.0.0", lifespan=lifespan)

    @api.post("/bookings", status_code=201)
    def reserve(slot: Slot, response: Response,
                idempotency_key: Annotated[UUID, Header()]) -> Booking:
        key = str(idempotency_key)
        values = (slot.room, slot.start.isoformat(), slot.end.isoformat())
        try:
            with closing(connect()) as db, db:
                # Acquire the writer lock before reading any availability.
                db.execute("BEGIN IMMEDIATE")
                previous = db.execute(
                    "SELECT id, room, start, end FROM bookings WHERE token=?", (key,)
                ).fetchone()
                if previous:
                    if tuple(previous)[1:] != values:
                        raise HTTPException(409, "Key already used for another request")
                    response.status_code = 200
                    return Booking(**dict(previous))
                conflict = db.execute(
                    "SELECT 1 FROM bookings WHERE room=? AND end>? AND start<? LIMIT 1",
                    values,
                ).fetchone()
                if conflict:
                    raise HTTPException(409, "Room is already reserved")
                cursor = db.execute(
                    "INSERT INTO bookings(token,room,start,end) VALUES(?,?,?,?)",
                    (key, *values),
                )
                return Booking(id=cursor.lastrowid, **slot.model_dump())
        except sqlite3.OperationalError as exc:
            if getattr(exc, "sqlite_errorcode", None) == sqlite3.SQLITE_BUSY:
                raise HTTPException(503, "Retry shortly", headers={"Retry-After": "1"}) from exc
            raise

    @api.get("/rooms/{room}/bookings")
    def schedule(room: str) -> list[Booking]:
        with closing(connect()) as db:
            rows = db.execute(
                "SELECT id,room,start,end FROM bookings WHERE room=? ORDER BY start", (room,)
            )
            return [Booking(**dict(row)) for row in rows]

    return api


app = create_app(os.getenv("ROOMSLOT_DB", "rooms.sqlite3"))
