import tempfile
import unittest
from pathlib import Path

from sensor_analyzer import (
    check_thresholds,
    load_sensor_data,
    parse_thresholds,
    summarize_columns,
)


class SensorAnalyzerTests(unittest.TestCase):
    def test_load_sensor_data(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "data.csv"
            path.write_text(
                "timestamp,temperature,current\n"
                "0.0,10,1.5\n"
                "0.1,12,1.7\n",
                encoding="utf-8",
            )
            data = load_sensor_data(str(path))
            self.assertEqual(data["temperature"], [10.0, 12.0])
            self.assertEqual(data["current"], [1.5, 1.7])

    def test_summarize_columns(self):
        summary = summarize_columns({"temperature": [10.0, 12.0, 14.0]})
        self.assertAlmostEqual(summary["temperature"]["mean"], 12.0)
        self.assertAlmostEqual(summary["temperature"]["min"], 10.0)
        self.assertAlmostEqual(summary["temperature"]["max"], 14.0)

    def test_threshold_detection(self):
        data = {"temperature": [20.0, 35.0]}
        thresholds = parse_thresholds(["temperature=30"])
        results = check_thresholds(data, thresholds)
        self.assertTrue(results["temperature"]["exceeded"])

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            load_sensor_data("does_not_exist.csv")

    def test_missing_numeric_columns_raises(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "data.csv"
            path.write_text(
                "timestamp,status\n"
                "0.0,ok\n"
                "0.1,ok\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                load_sensor_data(str(path))


if __name__ == "__main__":
    unittest.main()
