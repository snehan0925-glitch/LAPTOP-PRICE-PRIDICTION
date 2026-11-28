import unittest
from member_03_ml.model import load_training_data, train_model, predict_price

class ModelTests(unittest.TestCase):
    def test_dataset_has_expected_sample_size(self):
        self.assertEqual(len(load_training_data()), 12)

    def test_training_metrics_are_generated(self):
        metrics = train_model()
        self.assertEqual(metrics["records"], 12)
        self.assertIn("mae_inr", metrics)

    def test_prediction_is_non_negative(self):
        value = predict_price({"brand":"HP","processor":"Intel Core i5","ram_gb":8,"storage_gb":512,"screen_size":15.6})
        self.assertGreaterEqual(value, 0)

if __name__ == "__main__":
    unittest.main()
