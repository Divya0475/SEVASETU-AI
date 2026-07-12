from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from backend.api.routes import router
from backend.api.auth_routes import router as auth_router
from backend.database.models import create_tables
from backend.config import (
    API_TITLE,
    API_DESCRIPTION,
    API_VERSION
)

app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(router, prefix="/api", include_in_schema=False)
app.include_router(auth_router)
app.include_router(auth_router, prefix="/api", include_in_schema=False)

# Ensure DB tables exist on startup
create_tables()

# Project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# Serve CSS and JS
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
def serve_frontend():
    return FileResponse(
        os.path.join(FRONTEND_DIR, "index.html")
    )

@app.get("/dashboard")
@app.get("/dashboard.html")
def serve_dashboard():
    return FileResponse(os.path.join(FRONTEND_DIR, "dashboard.html"))

@app.get("/login")
@app.get("/login.html")
def serve_login():
    return FileResponse(
        os.path.join(FRONTEND_DIR, "login.html")
    )


@app.get("/register")
@app.get("/register.html")
def serve_register():
    return FileResponse(
        os.path.join(FRONTEND_DIR, "register.html")
    )