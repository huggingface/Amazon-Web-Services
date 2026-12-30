import copy
import json
from pathlib import Path
import runpy
import unittest
from urllib.parse import parse_qs, urlparse


GENERATOR = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/generate-recipes.py"))


def configurations():
    rows = []
    for instance, scenario, throughput, latency, price in (
        ("ml.g6e.xlarge", "general", 400, 800, 2.6),
        ("ml.g6e.xlarge", "max_throughput", 800, 1600, 2.6),
        ("ml.g6e.2xlarge", "general", 1000, 600, 2.8),
    ):
        name = f"{instance.removeprefix('ml.')}-{scenario}"
        rows.append({
            "id": f"example-model--{name}", "model_id": "Example/Model", "recipe_name": name,
            "scenario": {"id": scenario, "label": {"general": "General purpose", "max_throughput": "Maximum throughput"}[scenario]},
            "instance": {"type": instance, "price_per_hour_usd": price, "price_region": "us-east-1",
                         "accelerator": "NVIDIA L40S", "gpus": 1, "gpu_memory_gb": 48},
            "context_length": 32768, "engine": {"name": "vllm", "version": "0.34"},
            "image": {"registry_account": "763104351884", "repository": "huggingface-vllm", "digest": "sha256:" + "a" * 64, "tag": None},
            "deployment": {"environment": {"SM_VLLM_MODEL": "Example/Model", "SM_VLLM_MAX_MODEL_LEN": 32768},
                           "inference_ami_version": "al2023-ami-sagemaker-inference-gpu-4-1", "startup_health_check_timeout_s": 3600},
            "checks": {"chat": True, "streaming": True, "tool_calling": True, "reasoning": False, "vision": False},
            "failed_checks": [], "model_revision": "b" * 40,
            "measured": {"date": "2026-11-25", "region": "us-east-1"},
            "metrics": [{"suite": "concurrency", "concurrency": 64, "input_tokens": 1024, "output_tokens": 256,
                         "output_throughput": throughput, "median_ttft_ms": latency}],
            "use_cases": [{"concurrency": 64, "output_throughput": throughput, "median_ttft_ms": latency,
                           "definition": {"version": 7 if scenario == "general" else 6}}],
            "template_url": f"https://example.com/templates/{name}.json",
        })
    return rows


class ConfigurationTests(unittest.TestCase):
    def test_selector_labels_exclude_internal_environment_settings(self):
        rows = configurations()
        other = copy.deepcopy(rows[0])
        other["recipe_name"] = "balanced-alternative"
        other["deployment"]["environment"]["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
        rows.append(other)
        selectors = "".join(GENERATOR["configuration_selectors"](rows))
        self.assertNotIn("Measured on", selectors)
        self.assertIn(">General purpose</option>", selectors)
        self.assertIn(">Maximum throughput</option>", selectors)
        self.assertIn(">NVIDIA L40S</strong>", selectors)
        self.assertIn('>ml.g6e.xlarge</span>', selectors)
        self.assertNotIn("vLLM", selectors)
        self.assertNotIn("PYTORCH_CUDA_ALLOC_CONF", selectors)
        self.assertNotIn("expandable_segments", selectors)
        self.assertIn("PYTORCH_CUDA_ALLOC_CONF", "".join(GENERATOR["settings_table"](other, "Configuration details")))

    def test_deploy_inspection_and_creation_use_exact_variant(self):
        for row in configurations():
            with self.subTest(recipe=row["recipe_name"]):
                commands = "\n".join(GENERATOR["hf_aws_deploy"](row, False))
                self.assertEqual(commands.count(f"--recipe {row['recipe_name']}"), 2)
                self.assertIn(GENERATOR["endpoint_name"](row), commands)

    def test_same_instance_variants_have_distinct_valid_endpoint_names(self):
        rows = configurations()
        for row in rows:
            row["model_id"] = "Example/" + "LongModel" * 20
        names = [GENERATOR["endpoint_name"](row) for row in rows]
        self.assertEqual(len(set(names)), len(rows))
        for name in names:
            self.assertRegex(name, r"^[a-z][a-z0-9-]{0,62}$")

    def test_console_request_and_cleanup_share_variant_endpoint(self):
        for row in configurations():
            with self.subTest(recipe=row["recipe_name"]):
                endpoint = GENERATOR["endpoint_name"](row)
                query = parse_qs(urlparse(GENERATOR["console_url"](row, "us-east-1")).fragment.split("?", 1)[1])
                self.assertEqual(query["param_EndpointName"], [endpoint])
                self.assertEqual(query["templateURL"], [row["template_url"]])
                self.assertIn(f'endpoint_name = "{endpoint}"', "\n".join(GENERATOR["slim_usage"](row)))
                self.assertIn(f"deployments delete {endpoint}", "\n".join(GENERATOR["slim_cleanup"](row)))

    def test_model_page_keeps_measured_results_and_actions_with_their_recipe(self):
        rows = configurations()
        info = {"org_name": "Example", "org_avatar": None, "org": "Example", "license": "apache-2.0", "license_link": None, "gated": False}
        page = GENERATOR["model_page"]("Example/Model", rows, info, {"description": "A text model"}, {})
        self.assertEqual(
            [line for line in page.splitlines() if line.startswith("## ")],
            ["## About the model", "## Choose a configuration", "## Deploy your model",
             "## Invoke the Endpoints", "## Usage Notes", "## Clean up"],
        )
        deployment, rest = page.split("## Choose a configuration\n", 1)[1].split("## Invoke the Endpoints\n", 1)
        usage, cleanup = rest.split("## Clean up\n", 1)
        first_result = deployment.split("data-configuration-panel=", 1)[1]
        self.assertTrue(first_result.startswith(f'"{rows[2]["recipe_name"]}">'))
        self.assertIn("256–6,144", first_result)
        self.assertIn("32–768", first_result)
        for row in rows:
            with self.subTest(recipe=row["recipe_name"]):
                panel = f'data-configuration-panel="{row["recipe_name"]}"'
                endpoint = GENERATOR["endpoint_name"](row)
                _, deploy = deployment.split(panel)[1:]
                benchmarks = deployment.split(f'data-instance-choice="{row["recipe_name"]}"', 1)[1].split("</label>", 1)[0]
                self.assertIn(f'{row["use_cases"][0]["output_throughput"]:,} tokens/s', benchmarks)
                self.assertIn(f"--recipe {row['recipe_name']}", deploy)
                self.assertIn(f'endpoint_name = "{endpoint}"', usage.split(panel, 1)[1].split("\n</div>", 1)[0])
                self.assertIn(f"deployments delete {endpoint}", cleanup.split(panel, 1)[1].split("data-configuration-panel=", 1)[0])

    def test_legacy_rows_display_standard_benchmark_without_changing_identity(self):
        recipe = configurations()[0]
        row = {
            "model_id": recipe["model_id"], "recipe": recipe["recipe_name"],
            "image": "763104351884.dkr.ecr.us-east-1.amazonaws.com/huggingface-vllm@sha256:" + "a" * 64,
            "measured": recipe["measured"], "capabilities": recipe["checks"], "failed_checks": [],
            "instance": recipe["instance"], "environment": json.dumps(recipe["deployment"]["environment"]),
            "deployment": {key: value for key, value in recipe["deployment"].items() if key != "environment"},
            "context_length": 32768, "engine": recipe["engine"], "metrics": recipe["metrics"],
            "model_revision": recipe["model_revision"], "cloudformation_template_url": recipe["template_url"],
        }
        original = copy.deepcopy(row)
        self.assertEqual(GENERATOR["recipe_from_row"](row)["scenario"], {"id": "default", "label": "Standard benchmark"})
        self.assertEqual(row, original)
