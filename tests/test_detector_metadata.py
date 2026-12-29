import unittest
import sys
from types import ModuleType
from unittest.mock import patch

fake_sahi = ModuleType("sahi")
fake_sahi.AutoDetectionModel = object
fake_sahi_predict = ModuleType("sahi.predict")
fake_sahi_predict.get_sliced_prediction = None

with patch.dict(
    sys.modules,
    {"sahi": fake_sahi, "sahi.predict": fake_sahi_predict},
):
    from core.detector import BirdDetector


class DetectorMetadataTests(unittest.TestCase):
    def test_resolves_bird_class_from_export_metadata(self):
        detector = BirdDetector.__new__(BirdDetector)

        self.assertEqual(detector._resolve_bird_class_ids(), {14})


if __name__ == "__main__":
    unittest.main()
