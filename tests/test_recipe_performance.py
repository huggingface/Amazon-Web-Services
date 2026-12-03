"""Static output contract for the measured configuration comparison."""

import copy
import importlib.util
import math
from pathlib import Path
import re
import unittest


SPEC = importlib.util.spec_from_file_location(
    "recipe_performance", Path(__file__).resolve().parents[1] / "scripts" / "recipe_performance.py"
)
performance = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(performance)


def recipe(name="measured", price=4, throughput=120, ttft=800):
    return {
        "recipe_name": name,
        "instance": {"type": "ml.g6e.xlarge", "price_per_hour_usd": price, "price_region": "us-east-1"},
        "scenario": {"id": "chat", "label": "Chat"},
        "measured": {"date": "2026-11-25", "region": "us-east-2"},
        "metrics": [{"suite": "concurrency", "output_throughput": throughput, "median_ttft_ms": ttft,
                     "input_tokens": 1024, "output_tokens": 256, "concurrency": 64}],
    }


class PerformancePlotTests(unittest.TestCase):
    def render(self, rows):
        return "\n".join(performance.performance_plot(rows))

    def test_point_converts_latency_units_and_preserves_provenance(self):
        point = performance._point(recipe(), recipe()["metrics"][0])
        self.assertEqual(point["x"], 120)
        self.assertEqual(point["y"], 0.8)
        self.assertEqual(point["price"], 4)
        self.assertIn("us-east-2", point["provenance"])
        self.assertIn("2026-11-25", point["provenance"])

    def test_does_not_combine_latency_and_throughput_from_different_records(self):
        row = recipe()
        row["metrics"] = [
            {"suite": "single-request", "median_ttft_ms": 100},
            {"suite": "concurrency", "output_throughput": 200},
        ]
        output = self.render([row])
        self.assertIn("unavailable", output)
        self.assertNotIn("data-recipe=", output)

    def test_suites_are_separate_and_missing_configs_explained(self):
        other = recipe("long")
        other["metrics"][0]["suite"] = "long-decode"
        output = self.render([recipe(), other])
        self.assertIn('value="concurrency:64"', output)
        self.assertIn('data-performance-suite="long-decode (concurrency: 64)"', output)
        self.assertEqual(output.count('data-recipe="'), 2)

    def test_concurrency_values_are_separate_scopes(self):
        other = recipe("other-concurrency")
        other["metrics"][0]["concurrency"] = 16
        output = self.render([recipe(), other])
        self.assertIn('data-performance-suite="concurrency:16"', output)
        self.assertIn('data-performance-suite="concurrency:64"', output)

    def test_invalid_numbers_prices_and_unmeasured_rows_are_not_points(self):
        invalid = []
        for field in ("output_throughput", "median_ttft_ms"):
            for value in (None, float("nan"), float("inf"), -1, True, "12"):
                row = recipe()
                row["metrics"][0][field] = value
                invalid.append(row)
        for price in (None, 0, -2, float("inf"), float("nan"), True):
            invalid.append(recipe(price=price))
        unmeasured = recipe()
        unmeasured["measured"] = None
        invalid.append(unmeasured)
        wrong_region = recipe()
        wrong_region["instance"]["price_region"] = "us-west-2"
        invalid.append(wrong_region)
        for row in invalid:
            with self.subTest(row=row):
                self.assertNotIn('data-recipe="', self.render([row]))
        self.assertIn("unavailable", self.render([]))

    def test_zero_metrics_and_single_point_have_finite_scales(self):
        output = self.render([recipe(throughput=0, ttft=0)])
        self.assertIn('data-recipe="measured"', output)
        self.assertIn("0 tokens/s; median TTFT: 0 s", output)
        for value in re.findall(r'(?:cx|cy|r)="([\d.]+)"', output):
            self.assertTrue(math.isfinite(float(value)))
        self.assertNotIn('="nan"', output)
        self.assertNotIn('="inf"', output)

    def test_area_is_proportional_to_price(self):
        output = self.render([recipe("cheap", price=1), recipe("expensive", price=4)])
        radii = [float(radius) for radius in re.findall(r'<circle data-bubble[^>]+ r="([^\"]+)"', output)]
        self.assertAlmostEqual(radii[1] ** 2 / radii[0] ** 2, 4)

    def test_use_case_charts_exclude_legacy_workloads(self):
        baseline = recipe("legacy")
        measured = recipe("use-case")
        measured["metrics"][0]["suite"] = "use-case"
        measured["metrics"][0]["concurrency"] = 4
        output = self.render([baseline, measured])
        self.assertIn('data-recipe="use-case"', output)
        self.assertNotIn('data-recipe="legacy"', output)
        self.assertIn('data-performance-suite="concurrency:4"', output)
        self.assertNotIn('data-performance-suite="concurrency:64"', output)

    def test_configuration_table_keeps_each_loads_paired_measurements(self):
        row = recipe()
        row["metrics"] = [
            {"suite": "use-case", "concurrency": 16, "output_throughput": 20, "median_ttft_ms": 200},
            {"suite": "use-case", "concurrency": 64, "output_throughput": 60, "median_ttft_ms": 400},
        ]
        output = self.render([row])
        rows = [
            (scope, re.findall(r"<td[^>]*>(.*?)</td>", cells))
            for scope, cells in re.findall(
                r'<tr data-configuration-row data-suite="([^"]+)"[^>]*>(.*?)</tr>', output
            )
        ]
        self.assertEqual(rows, [
            ("concurrency:16", ["ml.g6e.xlarge", "Chat", "20", "0.2", "4.00"]),
            ("concurrency:64", ["ml.g6e.xlarge", "Chat", "60", "0.4", "4.00"]),
        ])

    def test_escaping_and_legacy_default_do_not_mutate_input(self):
        row = recipe('config{<"')
        row.pop("scenario")
        original = copy.deepcopy(row)
        output = self.render([row])
        self.assertIn('data-recipe="config&#123;&lt;&quot;"', output)
        self.assertIn("ml.g6e.xlarge - Balanced", output)
        self.assertEqual(row, original)


if __name__ == "__main__":
    unittest.main()
