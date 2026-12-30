import runpy
import unittest
from pathlib import Path


GENERATOR = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/generate-recipes.py"))


class ModalityTests(unittest.TestCase):
    def test_generic_tasks_use_explicit_input_capabilities(self):
        for task in (None, "any-to-any", "image-text-to-text"):
            with self.subTest(task=task):
                text, label = GENERATOR["modality"](
                    {"pipeline_tag": task},
                    {"capabilities": ["vision", "audio"]},
                    [{"checks": {"chat": True}}],
                )
                self.assertEqual(text, "T + I + A → T")
                self.assertEqual(label, "Text, image, and audio input to text output")
                badges = GENERATOR["modality_badges"](text, label)
                self.assertIn('title="Image"', badges)
                self.assertIn('title="Audio"', badges)

    def test_missing_task_uses_verified_chat_without_inventing_inputs(self):
        text, label = GENERATOR["modality"](
            {"pipeline_tag": None},
            {"capabilities": ["reasoning", "tool-calling", "omni"]},
            [{"checks": {"chat": True}}],
        )
        self.assertEqual(text, "T → T")
        self.assertEqual(label, "Text input to text output")

    def test_missing_task_without_chat_evidence_stays_unknown(self):
        for recipes in ([], [{"checks": {"chat": False}}], [{"checks": {"chat": None}}]):
            with self.subTest(recipes=recipes):
                text, _ = GENERATOR["modality"](
                    {"pipeline_tag": None}, {"capabilities": []}, recipes
                )
                self.assertEqual(text, "Modality unknown")

    def test_translation_and_audio_output_keep_their_task_semantics(self):
        for task, expected in (("translation", "T → T"), ("text-to-audio", "T → A")):
            with self.subTest(task=task):
                text, _ = GENERATOR["modality"](
                    {"pipeline_tag": task}, {"capabilities": []}, []
                )
                self.assertEqual(text, expected)
