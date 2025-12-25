import unittest
from fastapi.testclient import TestClient
from api.main import app

class TestAPI(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_health_endpoint(self):
        """
        Health endpoint should return 200 when API key is valid
        """
        response = self.client.get(
            "/health",
            headers={"x-api-key": "test"}
        )
        self.assertEqual(response.status_code, 200)

    def test_data_endpoint(self):
        """
        Data endpoint should be accessible with valid API key
        """
        response = self.client.get(
            "/data",
            headers={"x-api-key": "test"}
        )
        self.assertEqual(response.status_code, 200)
