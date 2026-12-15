# RoomSlot

A small FastAPI service for booking shared rooms. Two people can request the same lab at once. A client can also lose the first response and retry. RoomSlot handles both cases with a single SQLite transaction.

## Run locally

Use Python 3.12 in this directory.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn app:app
```

Explore [interactive docs](http://127.0.0.1:8000/docs) or run this twice in another terminal.

```sh
curl -i http://127.0.0.1:8000/bookings \
  -H 'Content-Type: application/json' \
  -H 'Idempotency-Key: 6acb55d4-57ad-4867-b508-9bb69c78bb79' \
  -d '{"room":"LAB-1","start":"2027-01-05T09:00:00+06:00","end":"2027-01-05T10:00:00+06:00"}'
curl http://127.0.0.1:8000/rooms/LAB-1/bookings
```

The first request creates a booking (201). A retry with the same UUID and equivalent times returns the original booking (200). A different UUID for that slot or a changed payload with the original UUID returns 409. Use a new UUID per logical reservation.

## Why it works

- Normalize offset-aware timestamps to UTC before comparison. Meetings can touch at a boundary. Durations must be positive and at most eight hours.
- BEGIN IMMEDIATE takes the SQLite writer lock before checking retries and overlap. A conflicting writer waits, then sees the committed booking. A busy timeout returns 503.
- The tests race eight writers for one interval and six retries for one key. Each test uses a temporary database.

## Scope

Local demonstration only. Set ROOMSLOT_DB to a file path to change storage. SQLite serializes all writes, including unrelated rooms. A multi-site deployment would need authentication, room permissions, retention rules, pagination and a shared transactional database. There is no cancellation or recurring booking support.
