"""Select SOVEREIGN modules and optionally run verified local helper scripts."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata

HOME = Path(__file__).resolve().parents[1]
TRUST = json.loads((HOME / "references/trusted.json").read_text(encoding="utf-8"))
UI = "ui-ux-pro-max"
ART = "motionsites-ai"
FILM = "ai-ui-ux-motion-engine"
MOTION = "brief2motion"
REVIEW = "impeccable"
TASKS = {
    UI: "tokens, UX e componentes",
    ART: "composição e mídia",
    FILM: "storyboard e fidelidade",
    MOTION: "implementação e movimento",
    REVIEW: "crítica e qualidade",
}


def normalize(brief):
    return unicodedata.normalize("NFKD", brief.lower()).encode("ascii", "ignore").decode()


def select(text):
    """Use the full brief to distinguish a quiet app from a cinematic page."""
    def has(pattern):
        return bool(re.search(pattern, text))

    app = has(r"\b(saas|dashboard|portal|app|admin|painel|plataforma|platform|formulario)\b")
    hero = has(r"landing|hero|portfolio|cinema|editorial|imersiv|experien|vitrine|showcase|premium")
    quiet = has(r"\b(sem|without|no|evite|evitar) (?:(?:qualquer|adicionar|usar|incluir|nenhum|nenhuma|adding|any) )*(anima|motion|movimento|efeitos|parallax|video ou animacao)")
    film = has(r"cinema|video|3d|frame|scroll|rolagem|filme|scrub|parallax")
    motion = film or has(r"motion|anima|interati|interactive|webgl|three[.]?js|transic|particles|particulas")
    audit = has(r"audit|critique|revise|review|polish|polimento|revisao|acessibilidade|accessibility|contraste")
    named = {k for k in TASKS if k in text}
    if "ui/ux pro max" in text: named.add(UI)
    if "motion engine" in text: named.add(FILM)
    if "motionsites" in text: named.add(ART)
    focused = has(r"\b(so|somente|apenas|exclusivamente|only|just)\b")
    if audit and focused and not named and not has(r"\b(crie|construa|implemente|build|create)\b"):
        return "review", [REVIEW]
    if named and (focused or not (app or hero or audit or film or has(r"\bsites?\b|pagina|web |dashboard"))):
        return "focused", [k for k in TASKS if k in named and not (quiet and k in (FILM, MOTION))]
    design = app or hero or motion or audit or has(r"\b(websites?|sites?|paginas?|web|interfaces?|ui|ux|layout|design|tipografia|cores|botoes|landing|telas?|components?|componentes?)\b")
    chosen = {
        UI: design and (not audit or app or hero),
        ART: design and (hero or not (app or audit or motion)),
        FILM: film and not quiet,
        MOTION: motion and not quiet,
        REVIEW: design,
    }
    mode = "operate" if app else "experience" if hero else "review" if audit else "general"
    return mode, [name for name in TASKS if chosen[name] or (name in named and not (quiet and name in (FILM, MOTION)))]


def locate(name):
    base = HOME / "modules"
    folder = base / name
    if base.is_symlink() or folder.is_symlink():
        return "changed", None
    if not folder.is_dir():
        return "missing", None
    for key, expected in TRUST[name].items():
        f = folder / key
        if not f.is_file() or f.is_symlink() or f.resolve() != f:
            return "changed", None
        if hashlib.sha256(f.read_bytes()).hexdigest() != expected:
            return "changed", None
    return "verified", folder


def execute(name, folder, command, script, *args):
    if "scripts/" + script not in TRUST[name]:
        raise ValueError("Helper missing from integrity manifest")
    env = {k: v for k, v in os.environ.items() if k in {
        "PATH", "HOME", "LANG", "TMPDIR", "SYSTEMROOT", "IMPECCABLE_BIN",
        "IMPECCABLE_HOME", "PLAYWRIGHT_BROWSERS_PATH", "USERPROFILE", "TEMP", "TMP",
    }}
    env.update(PYTHONDONTWRITEBYTECODE="1", DO_NOT_TRACK="1",
               IMPECCABLE_OFFLINE="1", IMPECCABLE_NO_TELEMETRY="1")
    try:
        proc = subprocess.run([command, str(folder / "scripts" / script), *map(str, args)],
                              capture_output=True, text=True, env=env, timeout=100)
        return {"exit": proc.returncode, "out": proc.stdout[:22000], "diagnostic": proc.stderr[:1800]}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"error": str(exc)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--compact", action="store_true", help="Show only step names, status and check outcomes")
    parser.add_argument("--site", type=Path, help="Trusted static site containing index.html")
    parser.add_argument("--run", action="store_true", help="Execute local checks, not just selection")
    parser.add_argument("--visual", action="store_true", help="Open the trusted site in Chromium for screenshots")
    parser.add_argument("--cinema", type=Path, help="Cinematic brief JSON")
    args = parser.parse_args()
    if args.visual and not (args.run and args.site):
        parser.error("--visual requires --run and --site")
    text = normalize(args.brief.read_text(encoding="utf-8")[:10000])
    mode, selection = select(text)
    result = {"mode": mode, "reduced_motion": True, "steps": [], "runs": {}}
    available = {}
    for name in selection:
        state, folder = locate(name)
        result["steps"].append({"name": name, "task": TASKS[name], "state": state})
        if folder:
            available[name] = folder

    def run(name, exe, script, *argv):
        if name in available:
            result["runs"][name + "/" + script] = execute(name, available[name], exe, script, *argv)

    if args.run:
        run(UI, sys.executable, "search.py", text.strip("- ")[:500], "--design-system")
        run(MOTION, "node", "route.mjs", args.brief.resolve(), "--json")
        if args.cinema:
            run(FILM, "node", "validate-cinematic-brief.mjs", args.cinema.resolve(), "--check-files")
        if args.site:
            site = args.site.resolve()
            if not (site / "index.html").is_file() or any(f.is_symlink() for f in site.rglob("*")):
                parser.error("Expected a self-contained site without symlinks")
            run(FILM, "node", "audit-motion-safety.mjs", site, "--strict")
            run(REVIEW, sys.executable, "engine.py", "detect", site)
            if args.visual and ART in available:
                shots = tempfile.mkdtemp(prefix="visual-", dir=args.brief.resolve().parent)
                run(ART, sys.executable, "shoot.py", site / "index.html", shots)
    if args.compact:
        for step in result["steps"]:
            print(step["name"], step["state"], "modules/" + step["name"] + "/GUIDE.md")
        for check, record in result["runs"].items():
            print(check, record.get("exit", record.get("error")))
        if not selection:
            print("No matching web task")
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(any(r.get("exit") != 0 for r in result["runs"].values()) or
               any(s["state"] != "verified" for s in result["steps"]))


if __name__ == "__main__":
    sys.exit(main())
