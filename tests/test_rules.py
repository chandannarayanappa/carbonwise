import json
from pathlib import Path
import unittest
from carbonwise import analyze

SAMPLE = json.loads(Path("example.json").read_text())


class AnalysisTest(unittest.TestCase):
    def test_behavior(self):
        report = analyze(SAMPLE)
        self.assertEqual(report[0]["Reduction kg CO₂e"], 80)
        self.assertEqual(report[1]["Reduction kg CO₂e"], -8.4)
        self.assertEqual(report[-1]["Reduction kg CO₂e"], 71.6)
        self.assertEqual(analyze({"activities": []})[-1]["Reduction kg CO₂e"], 0)
        for factor in [-1, float("nan"), float("inf"), True]:
            row = {**SAMPLE["activities"][0], "kg_per_unit": factor}
            with self.assertRaises(ValueError):
                analyze({"activities": [row]})

    def test_invalid_array_and_row(self):
        key = next(iter(SAMPLE))
        for data in [None, [], {}, {**SAMPLE, key: [None]},
                     {**SAMPLE, key: [{}] * 301}]:
            with self.subTest(data_type=type(data).__name__):
                with self.assertRaises(ValueError):
                    analyze(data)
