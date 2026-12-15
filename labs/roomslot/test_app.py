from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
from unittest import TestCase
from uuid import uuid4

from fastapi.testclient import TestClient

from app import create_app


class ReservationTests(TestCase):
    def setUp(self):
        tmp = self.enterContext(TemporaryDirectory())
        self.client = self.enterContext(TestClient(create_app(tmp + "/test.db")))

    def book(self, key=None, **changes):
        slot = dict(room="LAB-1", start="2027-01-05T09:00:00+06:00",
                    end="2027-01-05T10:00:00+06:00")
        return self.client.post("/bookings", json=slot | changes,
                                headers={"Idempotency-Key": str(key or uuid4())})

    def test_concurrent_writers(self):
        with ThreadPoolExecutor(8) as pool:
            codes = list(pool.map(lambda _: self.book().status_code, range(8)))
        self.assertCountEqual(codes, [201] + [409] * 7)

    def test_concurrent_retries(self):
        key = uuid4()
        with ThreadPoolExecutor(6) as pool:
            results = list(pool.map(lambda _: self.book(key), range(6)))
        self.assertCountEqual([r.status_code for r in results], [201] + [200] * 5)
        self.assertEqual(len({r.json()["id"] for r in results}), 1)

    def test_timezone_equivalence(self):
        key = uuid4()
        first = self.book(key)
        replay = self.book(key, start="2027-01-05T03:00:00Z")
        self.assertEqual(replay.status_code, 200)
        self.assertEqual(replay.json(), first.json())
        self.assertEqual(self.book(key, room="LAB-2").status_code, 409)

    def test_overlap_and_adjacency(self):
        self.assertEqual(self.book().status_code, 201)
        self.assertEqual(self.book(start="2027-01-05T02:30:00Z").status_code, 409)
        self.assertEqual(self.book(room="LAB-2").status_code, 201)
        self.assertEqual(self.book(start="2027-01-05T02:00:00Z",
                                   end="2027-01-05T03:00:00Z").status_code, 201)
        rows = self.client.get("/rooms/LAB-1/bookings").json()
        self.assertEqual([r["id"] for r in rows], [3, 1])
        self.assertNotIn("token", rows[0])

    def test_bad_windows(self):
        for end in ("2027-01-05T09:00:00", "2027-01-05T03:00:00Z", "2027-01-06T03:00:00Z"):
            self.assertEqual(self.book(end=end).status_code, 422)
