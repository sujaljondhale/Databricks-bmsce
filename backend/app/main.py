import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Register shared directory
SHARED_DIR = Path(__file__).resolve().parents[2] / "shared"
if str(SHARED_DIR) not in sys.path:
    sys.path.insert(0, str(SHARED_DIR))

from app.config import settings
from app.routers import (
    auth,
    genie,
    dean,
    students_educators,
    placement_admin,
    clubs,
    ops_research
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Unified API Server for 5-Developer Hackathon Team with Databricks Genie Agent Integration.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Enable CORS for frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all modular routers owned by the 5 developers
app.include_router(auth.router)
app.include_router(genie.router)
app.include_router(dean.router)
app.include_router(students_educators.router)
app.include_router(placement_admin.router)
app.include_router(clubs.router)
app.include_router(ops_research.router)


@app.get("/")
async def root():
    return {
        "project": settings.PROJECT_NAME,
        "status": "online",
        "documentation": "/docs",
        "genie_space": settings.DATABRICKS_GENIE_SPACE_ID
    }
