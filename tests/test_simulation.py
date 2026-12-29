import json
import subprocess
import sys
import unittest

from resilience_lab.simulation import Observation, diagnose, run_scenario


class SimulationTests(unittest.TestCase):
    def test_each_scenario_produces_expected_hypothesis(self):
        expectations = {
            "healthy": "no anomaly detected",
            "process-restarts": "process restart detected",
            "high-cpu": "high CPU usage",
            "high-memory": "high memory usage",
        }
        for scenario, hypothesis in expectations.items():
            with self.subTest(scenario=scenario):
                report = run_scenario(scenario)
                self.assertEqual(report["diagnosis"]["hypothesis"], hypothesis)
                self.assertEqual(report["actions_executed"], [])
                self.assertEqual(report["mode"], "simulation")

    def test_thresholds_and_precedence(self):
        self.assertEqual(diagnose(Observation("api", 0, 89, 89)).hypothesis, "no anomaly detected")
        self.assertEqual(diagnose(Observation("api", 1, 90, 90)).hypothesis, "high memory usage")
        self.assertEqual(diagnose(Observation("api", 0, 90, 0)).hypothesis, "high CPU usage")

    def test_cli_emits_json(self):
        result = subprocess.run(
            [sys.executable, "-m", "resilience_lab.cli", "high-cpu"],
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(json.loads(result.stdout)["diagnosis"]["hypothesis"], "high CPU usage")

    def test_cli_rejects_unknown_scenario(self):
        result = subprocess.run(
            [sys.executable, "-m", "resilience_lab.cli", "unknown"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
