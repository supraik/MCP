import os

from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from starlette.requests import Request
from starlette.responses import JSONResponse

mcp = MCPServer("my-profile")

# FAKE data only: there is no login, so anyone with the URL can read this.
PROFILE = {
    "name": "Asha Kumar",
    "email": "asha@example.com",
    "city": "Pune",
}

PROJECTS = [
    {"title": "Chat App", "skills": ["python", "websockets"]},
    {"title": "Portfolio Site", "skills": ["react", "css"]},
]


@mcp.tool()
def get_profile() -> dict:
    """Get my basic details (name, email, city) for filling in job forms."""
    return PROFILE


@mcp.tool()
def get_projects(skill: str) -> list[dict]:
    """Find my projects that use a given skill, for example 'python'."""
    return [p for p in PROJECTS if skill.lower() in p["skills"]]


@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> JSONResponse:
    """Health check endpoint for Render and browser verification."""
    return JSONResponse({"status": "ok", "server": "my-profile"})


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",  # accept visitors from the internet
        port=int(os.environ.get("PORT", 8000)),  # Render sets PORT for us
        stateless_http=True,
        # By default the SDK only accepts requests for "localhost".
        # This server is public, so that check is turned off.
        transport_security=TransportSecuritySettings(
            enable_dns_rebinding_protection=False
        ),
    )