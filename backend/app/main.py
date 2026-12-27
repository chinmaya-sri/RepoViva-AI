
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="RepoViva AI",
    description="AI-powered Project Understanding and Skill Verification Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "project": "RepoViva AI",
        "message": "Welcome to RepoViva AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "RepoViva AI Backend"
    }
from app.routers.repository import router as repository_router

app.include_router(repository_router)