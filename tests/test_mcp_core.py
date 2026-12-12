"""Tests for the deterministic MCP tool logic."""

import unittest

from server.core import audit_web_source, plan_web_experience, review_motion_safety


class MCPTools(unittest.TestCase):
    def test_plan_routes_motion_and_review(self):
        result = plan_web_experience(
            "Landing page with cinematic scroll and animation",
            "Request a demonstration",
            ["mobile", "desktop"],
            ["No external tracking"],
        )
        names = [item["module"] for item in result["modules"]]
        self.assertIn("motionsites-ai", names)
        self.assertIn("ai-ui-ux-motion-engine", names)
        self.assertIn("brief2motion", names)
        self.assertIn("impeccable", names)

    def test_plan_has_safe_default(self):
        result = plan_web_experience("Simple internal interface", "Complete the task")
        self.assertEqual([item["module"] for item in result["modules"]], ["ui-ux-pro-max", "impeccable"])

    def test_source_audit_finds_material_issues(self):
        result = audit_web_source(
            "<html><body><img src='x'><button></button><input id='email'><h2>Hi</h2></body></html>",
            "button { outline: none; transition: all .2s; }",
        )
        codes = {item["code"] for item in result["findings"]}
        self.assertTrue({"document-language", "document-title", "viewport", "missing-h1", "image-alt", "form-label", "button-name", "focus-indicator", "reduced-motion"}.issubset(codes))

    def test_source_audit_accepts_baseline(self):
        result = audit_web_source(
            "<!doctype html><html lang='en'><head><title>Example</title><meta name='viewport' content='width=device-width'></head><body><h1>Example</h1><img src='x' alt=''><label for='email'>Email</label><input id='email'><button>Send</button></body></html>",
            "button:focus-visible { outline: 2px solid; }",
        )
        self.assertEqual(result["summary"]["high"], 0)

    def test_motion_review(self):
        result = review_motion_safety("Use prefers-reduced-motion, preserve keyboard focus, show a static fallback, target 60 fps, and allow users to pause.")
        self.assertEqual(result["covered"], result["total"])

    def test_input_limits(self):
        with self.assertRaises(ValueError):
            audit_web_source("")


if __name__ == "__main__":
    unittest.main()
