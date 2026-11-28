import unittest
from member_01_backend.app import app, initialise

class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        initialise()
    def setUp(self):
        self.client = app.test_client()
    def test_health(self):
        self.assertEqual(self.client.get("/api/health").status_code, 200)
    def test_laptop_catalogue(self):
        data = self.client.get("/api/laptops").get_json()
        self.assertEqual(data["count"], 12)
    def test_prediction(self):
        response = self.client.post("/api/predict-price", json={
            "brand":"HP","processor":"Intel Core i5","ram_gb":8,
            "storage":"512 GB SSD","screen_size":15.6
        })
        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.get_json()["predicted_price"], 0)
    def test_invalid_prediction(self):
        response = self.client.post("/api/predict-price", json={"ram_gb":999})
        self.assertEqual(response.status_code, 400)
    def test_recommendations(self):
        response = self.client.post("/api/recommend", json={"budget":60000})
        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.get_json()["count"], 0)

if __name__ == "__main__":
    unittest.main()
