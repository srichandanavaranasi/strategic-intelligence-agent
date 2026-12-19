"""Basic tests for Member 3 analysis module."""
import unittest
from unittest.mock import patch
from backend.analysis_engine import analyse_event
from backend.prompts import build_analysis_prompt
from backend.hindsight.memory import store_memory, retrieve_memory, reflect_memory


class AnalysisTests(unittest.TestCase):
    def test_prompt_contains_event_and_history(self):
        prompt = build_analysis_prompt(
            {"event_type": "pricing_change", "description": "Price reduced"},
            [{"decision": "Monitor"}],
        )
        self.assertIn("Price reduced", prompt)
        self.assertIn("Monitor", prompt)

    @patch("backend.analysis_engine.get_history", return_value=[])
    @patch("backend.analysis_engine.retrieve_memory", return_value=[])
    def test_fallback_returns_three_options(self, _recall, _history):
        result = analyse_event(
            {"event_type": "pricing_change", "description": "Price reduced",
             "evidence_status": "fictional_demo"},
            competitor_id=1,
        )
        self.assertEqual(result["mode"], "rule_based_demo")
        self.assertEqual(
            [x["option"] for x in result["strategic_options"]],
            ["Respond", "Monitor", "No Action"],
        )

    def test_empty_memory_content_rejected(self):
        with self.assertRaises(ValueError):
            store_memory("")

    def test_recall_placeholder_returns_list(self):
        self.assertEqual(retrieve_memory("pricing event"), [])

    def test_reflect_placeholder_reports_unavailable(self):
        self.assertFalse(reflect_memory("pricing event")["available"])


if __name__ == "__main__":
    unittest.main()
