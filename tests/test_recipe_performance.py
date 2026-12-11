"""Measured results shown for one selected recipe."""

import runpy
import unittest
from pathlib import Path


GENERATOR = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/generate-recipes.py"))


def render(*, use_case=None, metrics=()):
    return "\n".join(GENERATOR["slim_results"]({
        "scenario": {"id": "general" if use_case is not None else "default"},
        "use_cases": [use_case] if use_case is not None else [],
        "metrics": metrics,
        "measured": {"date": "2026-11-25", "region": "us-east-2"},
    }))


class RecipePerformanceTests(unittest.TestCase):
    def test_selects_the_published_operating_point_even_when_other_loads_are_flagged(self):
        output = render(use_case={
            "concurrency": 32, "median_ttft_ms": 800, "output_throughput": 1234.5, "slo_met": False,
            "load_points": [
                {"concurrency": 32, "operating_point": True, "median_ttft_ms": 800, "output_throughput": 1234.5},
                {"concurrency": 64, "operating_point": True, "median_ttft_ms": 22000, "output_throughput": 1500},
            ],
        })
        self.assertIn("32 concurrent requests", output)
        self.assertIn("0.8 s", output)
        self.assertIn("1,234.5 tokens/s", output)
        self.assertNotIn("benchmark latency targets", output)
        self.assertIn("Measured on 25 Nov 2026.", output)
        self.assertNotIn("us-east-2", output)
        self.assertNotIn("64 concurrent requests", output)
        self.assertNotIn("1,500 tokens/s", output)

    def test_legacy_results_report_only_the_single_request_workload(self):
        output = render(metrics=[
            {"suite": "concurrency", "concurrency": 64, "median_ttft_ms": 4000, "output_throughput": 800},
            {"suite": "single-request", "concurrency": 1, "median_ttft_ms": 90, "output_throughput": 37},
        ])
        self.assertIn("1 concurrent request", output)
        self.assertIn("0.09 s", output)
        self.assertIn("37 tokens/s", output)
        self.assertNotIn("800 tokens/s", output)

    def test_missing_measurements_are_not_borrowed_from_another_load(self):
        output = render(
            use_case={"concurrency": 4, "median_ttft_ms": 0, "output_throughput": None},
            metrics=[{"suite": "concurrency", "concurrency": 64, "output_throughput": 800}],
        )
        self.assertIn("0 s", output)
        self.assertIn("Not measured", output)
        self.assertNotIn("800 tokens/s", output)
        self.assertIn("Benchmark results are not available", render())


if __name__ == "__main__":
    unittest.main()
