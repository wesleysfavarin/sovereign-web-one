"""Deterministic, dependency-free logic exposed by the MCP tools."""

from __future__ import annotations

from html.parser import HTMLParser
import re
from typing import Any


MAX_INPUT = 100_000

MODULES = {
    "ui-ux-pro-max": {
        "keywords": ("dashboard", "saas", "product", "component", "design system", "painel", "produto", "componente"),
        "purpose": "Define design tokens, hierarchy, components, and interface states.",
        "deliverables": ["design tokens", "component states", "responsive hierarchy"],
    },
    "motionsites-ai": {
        "keywords": ("landing", "hero", "editorial", "portfolio", "campaign", "página", "pagina", "campanha"),
        "purpose": "Direct composition, typography, and media for expressive pages.",
        "deliverables": ["composition direction", "typography direction", "media plan"],
    },
    "ai-ui-ux-motion-engine": {
        "keywords": ("scroll", "video", "vídeo", "3d", "webgl", "cinematic", "cinemático", "scene", "cena"),
        "purpose": "Plan scroll, video, 3D, and cinematic scene sequences with fallbacks.",
        "deliverables": ["scene sequence", "performance budget", "static fallback"],
    },
    "brief2motion": {
        "keywords": ("motion", "animation", "animate", "interaction", "animação", "animacao", "interação", "interacao"),
        "purpose": "Translate interaction and motion intent into browser behavior.",
        "deliverables": ["interaction states", "motion timing", "reduced-motion behavior"],
    },
    "impeccable": {
        "keywords": ("audit", "review", "accessibility", "contrast", "polish", "auditoria", "revisão", "revisao", "acessibilidade"),
        "purpose": "Audit and prioritize visual, interaction, and accessibility corrections.",
        "deliverables": ["prioritized findings", "accessibility checks", "verification checklist"],
    },
}


def _bounded(value: str, field: str) -> str:
    value = value.strip()
    if not value:
        raise ValueError(f"{field} must not be empty")
    if len(value) > MAX_INPUT:
        raise ValueError(f"{field} exceeds the {MAX_INPUT}-character limit")
    return value


def plan_web_experience(
    brief: str,
    primary_action: str,
    target_devices: list[str] | None = None,
    constraints: list[str] | None = None,
) -> dict[str, Any]:
    """Route a brief to relevant modules and return a concrete delivery plan."""
    brief = _bounded(brief, "brief")
    primary_action = _bounded(primary_action, "primary_action")
    devices = [item.strip() for item in (target_devices or ["mobile", "desktop"]) if item.strip()][:8]
    limits = [item.strip() for item in (constraints or []) if item.strip()][:20]
    searchable = f"{brief} {primary_action} {' '.join(limits)}".lower()

    selected = []
    for name, module in MODULES.items():
        if any(keyword in searchable for keyword in module["keywords"]):
            selected.append(name)

    if not selected:
        selected = ["ui-ux-pro-max", "impeccable"]
    elif "impeccable" not in selected:
        selected.append("impeccable")

    routed = [
        {
            "module": name,
            "purpose": MODULES[name]["purpose"],
            "deliverables": MODULES[name]["deliverables"],
        }
        for name in selected
    ]
    checks = [
        "Primary action is usable with keyboard only",
        "Text and controls meet contrast requirements",
        "Layout is verified at each target device size",
        "Loading, error, empty, and success states are defined where applicable",
    ]
    if "brief2motion" in selected or "ai-ui-ux-motion-engine" in selected:
        checks.extend([
            "Reduced-motion fallback is implemented",
            "Animation does not block scrolling, focus, or input",
        ])

    return {
        "primary_action": primary_action,
        "target_devices": devices,
        "constraints": limits,
        "modules": routed,
        "workflow": [
            "Confirm content and success criteria",
            "Define structure, tokens, and interaction states",
            "Implement the smallest complete primary flow",
            "Run accessibility and responsive checks",
            "Document limitations and pending checks",
        ],
        "acceptance_checks": checks,
    }


class _HTMLAuditParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang = False
        self.has_title = False
        self.in_title = False
        self.title_text = ""
        self.viewport = False
        self.h1_count = 0
        self.images = 0
        self.images_missing_alt = 0
        self.inputs: list[tuple[str, bool, str]] = []
        self.label_fors: set[str] = set()
        self.buttons: list[dict[str, Any]] = []
        self._button_index: int | None = None
        self.links_without_href = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {key.lower(): (value or "") for key, value in attrs}
        tag = tag.lower()
        if tag == "html" and values.get("lang", "").strip():
            self.html_lang = True
        elif tag == "title":
            self.has_title = True
            self.in_title = True
        elif tag == "meta" and values.get("name", "").lower() == "viewport":
            self.viewport = bool(values.get("content", "").strip())
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "img":
            self.images += 1
            if "alt" not in values:
                self.images_missing_alt += 1
        elif tag == "label" and values.get("for"):
            self.label_fors.add(values["for"])
        elif tag in {"input", "select", "textarea"}:
            kind = values.get("type", "text").lower()
            if kind != "hidden":
                named = bool(values.get("aria-label") or values.get("aria-labelledby") or values.get("title"))
                self.inputs.append((values.get("id", ""), named, tag))
        elif tag == "button":
            named = bool(values.get("aria-label") or values.get("aria-labelledby") or values.get("title"))
            self.buttons.append({"named": named, "text": ""})
            self._button_index = len(self.buttons) - 1
        elif tag == "a" and not values.get("href", "").strip():
            self.links_without_href += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False
        elif tag.lower() == "button":
            self._button_index = None

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data
        if self._button_index is not None:
            self.buttons[self._button_index]["text"] += data


def audit_web_source(html: str, css: str = "") -> dict[str, Any]:
    """Run deterministic static accessibility and resilience checks."""
    html = _bounded(html, "html")
    if len(css) > MAX_INPUT:
        raise ValueError(f"css exceeds the {MAX_INPUT}-character limit")
    parser = _HTMLAuditParser()
    parser.feed(html)
    findings: list[dict[str, str]] = []

    def add(code: str, severity: str, message: str, recommendation: str) -> None:
        findings.append({
            "code": code,
            "severity": severity,
            "message": message,
            "recommendation": recommendation,
        })

    if not parser.html_lang:
        add("document-language", "high", "The document has no declared language.", "Set a valid lang attribute on the html element.")
    if not parser.has_title or not parser.title_text.strip():
        add("document-title", "high", "The document has no meaningful title.", "Add a concise, unique title element.")
    if not parser.viewport:
        add("viewport", "medium", "No configured viewport was found.", "Add a responsive viewport meta element.")
    if parser.h1_count == 0:
        add("missing-h1", "medium", "No level-one heading was found.", "Add one descriptive h1 for the page topic.")
    elif parser.h1_count > 1:
        add("multiple-h1", "low", f"Found {parser.h1_count} level-one headings.", "Confirm that one primary h1 best represents the page topic.")
    if parser.images_missing_alt:
        add("image-alt", "high", f"{parser.images_missing_alt} of {parser.images} images omit alt.", "Add alt text; use alt=\"\" only for decorative images.")
    unlabeled = sum(1 for control_id, named, _ in parser.inputs if not named and (not control_id or control_id not in parser.label_fors))
    if unlabeled:
        add("form-label", "high", f"{unlabeled} form controls lack a detectable label.", "Associate a label with for/id or provide an accessible name.")
    unnamed_buttons = sum(1 for item in parser.buttons if not item["named"] and not item["text"].strip())
    if unnamed_buttons:
        add("button-name", "high", f"{unnamed_buttons} buttons have no detectable accessible name.", "Add visible text or an aria-label.")
    if parser.links_without_href:
        add("link-target", "medium", f"{parser.links_without_href} anchor elements have no href.", "Use a button for actions or provide a valid link target.")

    css_lower = css.lower()
    if css.strip():
        if re.search(r"outline\s*:\s*(none|0)\b", css_lower) and ":focus" not in css_lower:
            add("focus-indicator", "high", "CSS removes outlines without a detected focus replacement.", "Provide a visible :focus-visible style before removing default outlines.")
        if ("animation" in css_lower or "transition" in css_lower) and "prefers-reduced-motion" not in css_lower:
            add("reduced-motion", "medium", "Motion CSS has no detected reduced-motion fallback.", "Add a prefers-reduced-motion media query that disables nonessential motion.")

    counts = {level: sum(1 for item in findings if item["severity"] == level) for level in ("high", "medium", "low")}
    return {
        "summary": {"findings": len(findings), **counts},
        "findings": findings,
        "checks_performed": [
            "document language and title",
            "responsive viewport and heading structure",
            "image alternatives and control names",
            "link semantics",
            "focus visibility and reduced-motion CSS when CSS is supplied",
        ],
        "limitations": [
            "Static source inspection does not replace browser, screen-reader, keyboard, contrast, or responsive visual testing.",
            "Rendered state and JavaScript-generated content are not evaluated.",
        ],
    }


def review_motion_safety(motion_spec: str) -> dict[str, Any]:
    """Check whether a motion specification covers accessibility and resilience."""
    text = _bounded(motion_spec, "motion_spec")
    lower = text.lower()
    checks = {
        "reduced_motion": any(term in lower for term in ("prefers-reduced-motion", "reduced motion", "redução de movimento", "reduzir movimento")),
        "keyboard_or_focus": any(term in lower for term in ("keyboard", "focus", "teclado", "foco")),
        "static_fallback": any(term in lower for term in ("static fallback", "fallback estático", "fallback estatico", "poster", "no-js")),
        "performance_budget": any(term in lower for term in ("performance budget", "frame budget", "60 fps", "30 fps", "orçamento de performance", "orcamento de performance")),
        "interruptibility": any(term in lower for term in ("cancel", "interrupt", "pause", "cancelar", "interromper", "pausar")),
    }
    recommendations = {
        "reduced_motion": "Define a reduced-motion path that preserves content and the primary action.",
        "keyboard_or_focus": "State how focus and keyboard input behave during motion.",
        "static_fallback": "Provide a static or low-motion fallback for unsupported or constrained devices.",
        "performance_budget": "Set a measurable frame or asset budget and a degradation rule.",
        "interruptibility": "Make long or user-triggered motion pausable, cancellable, or safely interruptible.",
    }
    missing = [recommendations[key] for key, passed in checks.items() if not passed]
    return {
        "checks": checks,
        "covered": sum(checks.values()),
        "total": len(checks),
        "recommendations": missing,
        "note": "This is a specification review; verify the implemented experience in a browser and with reduced-motion enabled.",
    }
