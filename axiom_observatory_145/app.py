from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import os

app = FastAPI(
    title="axiom-observatory-145",
    description="An open source design system that's fully customizable and agent ready",
    version="0.1.0",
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
        "version": "0.1.0",
        "description": "An open source design system that's fully customizable and agent ready",
    }

# Serve static files from the React build at /app path (not root)
frontend_dist = "/var/lib/alan-portfolio/workspaces/alan/axiom-observatory-145/frontend/dist"
if os.path.isdir(frontend_dist):
    app.mount("/app", StaticFiles(directory=frontend_dist, html=True), name="frontend")
