from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import os

# Read version from VERSION file at repo root
version_path = os.path.join(os.path.dirname(__file__), "..", "VERSION")
with open(version_path, "r") as f:
    __version__ = f.read().strip()

app = FastAPI(
    title="axiom-observatory-145",
    description="An open source design system that's fully customizable and agent ready",
    version=__version__,
)

# Health endpoint MUST be registered BEFORE static mount
@app.get("/health", tags=["health"])
async def health():
    """Health check endpoint."""
    return {"status": "ok", "service": "axiom-observatory-145"}

# Info endpoint
@app.get("/info", tags=["info"])
async def info():
    """Service info endpoint."""
    return {
        "service": "axiom-observatory-145",
        "version": __version__,
        "description": "An open source design system that's fully customizable and agent ready",
    }

# Serve static files from the React build at /app path (not root)
frontend_dist = "/var/lib/alan-portfolio/workspaces/alan/axiom-observatory-145/frontend/dist"
if os.path.isdir(frontend_dist):
    app.mount("/app", StaticFiles(directory=frontend_dist, html=True), name="frontend")
