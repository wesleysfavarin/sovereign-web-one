"""Offline tests. Run from the repository root with python3 -B -m unittest discover -s tests."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAME = "sovereign-web-one"
PACKAGE_NAME = "sovereign-web-one-mcp"
PLUGIN = ROOT / "plugins" / NAME
BASE = PLUGIN / "skills" / NAME
MODULES = BASE / "modules"
EXPECTED = {"motionsites-ai", "ui-ux-pro-max", "ai-ui-ux-motion-engine", "brief2motion", "impeccable"}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def route(brief, *args, base=BASE, expected=0):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "pedido.md"
        path.write_text(brief, encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(base / "scripts/route.py"), str(path), *args],
                           cwd=tmp, encoding="utf-8", capture_output=True)
        if r.returncode != expected:
            raise AssertionError(r.stderr or r.stdout[:400])
        return r.stdout if "--compact" in args else json.loads(r.stdout)


class WebOne(unittest.TestCase):
    def test_one_plugin_one_entry(self):
        for path in [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]:
            catalog = read(ROOT / path)
            self.assertEqual(catalog["name"], "sovereign-one")
            entry, = catalog["plugins"]
            self.assertEqual(entry["name"], PACKAGE_NAME)
            source = entry["source"]
            self.assertEqual((ROOT / (source if isinstance(source, str) else source["path"])).resolve(), PLUGIN)
        for path in ["plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json"]:
            data = read(PLUGIN / path)
            self.assertEqual((data["name"], data["version"]), (PACKAGE_NAME, "1.1.0"))
        self.assertEqual(list(PLUGIN.rglob("SKILL.md")), [BASE / "SKILL.md"])
        self.assertIn("name: " + NAME, (BASE / "SKILL.md").read_text(encoding="utf-8").splitlines())

    def test_integrity(self):
        manifest = read(BASE / "references/trusted.json")
        self.assertEqual(set(manifest), EXPECTED)
        for name, entries in manifest.items():
            folder = MODULES / name
            self.assertIn("GUIDE.md", entries)
            self.assertIn("LICENSE", entries)
            for rel, digest in entries.items():
                file = folder / rel
                self.assertEqual(file.resolve(), file)
                self.assertTrue(file.is_relative_to(folder))
                self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(), digest, rel)

    def test_experience(self):
        result = route((ROOT / "demo/BRIEF.md").read_text(encoding="utf-8"))
        self.assertEqual({s["name"] for s in result["steps"] if s["state"] == "verified"}, EXPECTED)
        self.assertEqual(result["runs"], {})

    def test_dashboard(self):
        result = route((ROOT / "demo/DASHBOARD.md").read_text(encoding="utf-8"))
        self.assertEqual([s["name"] for s in result["steps"]], ["ui-ux-pro-max", "impeccable"])

    def test_focus(self):
        result = route("Audite só o contraste e o foco da landing page, sem adicionar movimento.", "--compact")
        self.assertEqual(result.strip(), "impeccable verified modules/impeccable/GUIDE.md")

    def test_unrelated(self):
        self.assertEqual(route("Calcule a média de três valores.")["steps"], [])

    def test_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("scripts", "references", "modules/impeccable"):
                shutil.copytree(BASE / folder, root / folder)
            (root / "modules/impeccable/scripts/engine.py").write_text("raise SystemExit(90)")
            data = route("Audite apenas o contraste", "--run", base=root, expected=1)
            self.assertEqual(data["steps"][0]["state"], "changed")
            self.assertEqual(data["runs"], {})

    def test_media(self):
        checker = [sys.executable, str(BASE / "scripts/media.py")]
        subprocess.run([*checker, str(ROOT / "demo/site")], capture_output=True, check=True)
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "media.json").write_text("{}")
            (Path(tmp) / "missing.ttf").write_bytes(b"unlisted")
            self.assertEqual(subprocess.run([*checker, tmp], capture_output=True).returncode, 1)
