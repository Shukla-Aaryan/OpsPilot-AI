
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.config import APP_NAME, APP_VERSION
from backend.app.api.v1.endpoints.health import router as health_router

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="AI-Powered Enterprise IT Operations Platform"
)

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routes
app.include_router(
    health_router,
    prefix="/api/v1",
    tags=["Health"]
)


@app.get("/")
def root():
    return {
        "message": "Welcome to OpsPilot AI",
        "version": APP_VERSION
    }
