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
        ("ml.g6e.xlarge", "balanced", 400, 800, 2.6),
        ("ml.g6e.xlarge", "max-throughput", 800, 1600, 2.6),
        ("ml.g6e.2xlarge", "balanced", 1000, 600, 2.8),
    ):
        name = f"{instance.removeprefix('ml.')}-{scenario}"
        rows.append({
            "id": f"example-model--{name}", "model_id": "Example/Model", "recipe_name": name,
            "scenario": {"id": f"{scenario}-{instance}", "label": scenario.replace("-", " ").title()},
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
        self.assertIn("Balanced (vLLM 0.34 DLC, 32,768 tokens)", selectors)
        self.assertIn('font-semibold">Instance type<select', selectors)
        self.assertIn('font-semibold">Use case<select', selectors)
        self.assertNotIn("Use case / scenario", selectors)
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

    def test_model_page_retains_all_variants_in_each_action_section(self):
        rows = configurations()
        info = {"org_name": "Example", "org_avatar": None, "org": "Example", "license": "apache-2.0", "license_link": None, "gated": False}
        page = GENERATOR["model_page"]("Example/Model", rows, info, {"description": "A text model"}, {})
        for heading, following in (("Choose a configuration", "Deploy"), ("Deploy", "Use the endpoint"), ("Use the endpoint", "Clean up")):
            section = page.split(f"## {heading}\n", 1)[1].split(f"## {following}\n", 1)[0]
            for row in rows:
                self.assertIn(f'data-configuration-panel="{row["recipe_name"]}"', section)
        for row in rows:
            self.assertIn(f'<option value="{row["recipe_name"]}"', page)
        comparison, deployment = page.split("## Deploy\n", 1)
        self.assertNotIn("<div data-configuration-controls hidden>", comparison)
        self.assertIn("<div data-configuration-controls hidden>", deployment.split("## Use the endpoint\n", 1)[0])
        self.assertIn("Choose the configuration to deploy below", deployment)
        self.assertIn("**Use this configuration**", deployment)

    def test_chart_selection_applies_exact_choice_and_cleans_up_listener(self):
        script = GENERATOR["CONFIGURATION_SCRIPT"]
        self.assertIn("const choice = choices.find(item => item.value === event.detail);", script)
        self.assertIn("if (choice) { apply(choice); }", script)
        self.assertIn('root.addEventListener("selectconfiguration", selectConfiguration);', script)
        self.assertIn('root.removeEventListener("selectconfiguration", selectConfiguration);', script)
        self.assertIn(
            "scenario.replaceChildren(...choices.filter(item => item.instance === choice.instance).map(item => item.option));",
            script,
        )

    def test_legacy_rows_display_balanced_without_changing_identity(self):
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
        self.assertEqual(GENERATOR["recipe_from_row"](row)["scenario"], {"id": "default", "label": "Balanced"})
        self.assertEqual(row, original)
