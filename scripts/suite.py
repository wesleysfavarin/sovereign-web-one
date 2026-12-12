"""Run the local SOVEREIGN design router from a checkout."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    suite = "sovereign-web-one"
    route = root / "plugins" / suite / "skills" / suite / "scripts" / "route.py"
    runpy.run_path(str(route), run_name="__main__")
