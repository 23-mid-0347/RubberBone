import unittest

from fastapi.testclient import TestClient

from backend.app import app


class BackendTests(unittest.TestCase):
    def test_health(self):
        with TestClient(app) as client:
            health = client.get("/health")
            self.assertEqual(health.status_code, 200)
            self.assertEqual(health.json(), {"status": "ok"})
