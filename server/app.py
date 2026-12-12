"""Public Streamable HTTP MCP endpoint for SOVEREIGN Web One."""

from __future__ import annotations

import os
from typing import Any

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from starlette.requests import Request
from starlette.responses import JSONResponse, PlainTextResponse
import uvicorn

from .core import audit_web_source as run_source_audit
from .core import plan_web_experience as create_plan
from .core import review_motion_safety as run_motion_review


def _allowed_hosts() -> list[str]:
    hosts = ["localhost", "localhost:*", "127.0.0.1", "127.0.0.1:*"]
    for variable in ("RAILWAY_PUBLIC_DOMAIN", "VERCEL_URL", "VERCEL_PROJECT_PRODUCTION_URL", "MCP_ALLOWED_HOSTS"):
        for value in os.getenv(variable, "").split(","):
            value = value.strip().removeprefix("https://").removeprefix("http://").rstrip("/")
            if value and value not in hosts:
                hosts.append(value)
    return hosts


READ_ONLY = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=True,
    openWorldHint=False,
)

mcp = FastMCP(
    "sovereign-web-one",
    instructions=(
        "Use these read-only tools for web experience planning and deterministic source checks. "
        "Do not claim that static checks replace browser, accessibility, or device testing. "
        "Never include credentials, private customer data, or secrets in tool inputs."
    ),
    website_url="https://wesleysfavarin.github.io/sovereign-web-one/",
    host="0.0.0.0",
    port=int(os.getenv("PORT", "8000")),
    streamable_http_path="/mcp",
    stateless_http=True,
    json_response=True,
    max_request_body_size=262_144,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=_allowed_hosts(),
        allowed_origins=["http://localhost:*", "http://127.0.0.1:*"],
    ),
)


@mcp.tool(
    title="Plan a web experience",
    description="Route a concrete website or interface brief to the relevant SOVEREIGN modules and return an implementation workflow with acceptance checks.",
    annotations=READ_ONLY,
    structured_output=True,
)
def plan_web_experience(
    brief: str,
    primary_action: str,
    target_devices: list[str] | None = None,
    constraints: list[str] | None = None,
) -> dict[str, Any]:
    return create_plan(brief, primary_action, target_devices, constraints)


@mcp.tool(
    title="Audit web source",
    description="Inspect supplied HTML and optional CSS for deterministic accessibility and resilience issues. Use on source code, not on URLs.",
    annotations=READ_ONLY,
    structured_output=True,
)
def audit_web_source(html: str, css: str = "") -> dict[str, Any]:
    return run_source_audit(html, css)


@mcp.tool(
    title="Review motion safety",
    description="Review a proposed web motion specification for reduced-motion behavior, focus handling, fallbacks, performance budgets, and interruptibility.",
    annotations=READ_ONLY,
    structured_output=True,
)
def review_motion_safety(motion_spec: str) -> dict[str, Any]:
    return run_motion_review(motion_spec)


app = mcp.streamable_http_app()


async def health(_: Request) -> JSONResponse:
    return JSONResponse({"status": "ok", "service": "sovereign-web-one", "version": "1.1.0"})


async def homepage(_: Request) -> JSONResponse:
    return JSONResponse({
        "name": "SOVEREIGN Web One",
        "mcp": "/mcp",
        "privacy": "https://wesleysfavarin.github.io/sovereign-web-one/privacy.html",
        "terms": "https://wesleysfavarin.github.io/sovereign-web-one/terms.html",
        "support": "https://wesleysfavarin.github.io/sovereign-web-one/support.html",
    })


async def domain_challenge(_: Request) -> PlainTextResponse:
    token = os.getenv("OPENAI_APPS_CHALLENGE", "").strip()
    if not token:
        return PlainTextResponse("Domain verification token is not configured.", status_code=404)
    return PlainTextResponse(token)


app.add_route("/health", health, methods=["GET"])
app.add_route("/", homepage, methods=["GET"])
app.add_route("/.well-known/openai-apps-challenge", domain_challenge, methods=["GET"])


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "8000")), log_level="info")
