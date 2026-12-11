
from fastapi import FastAPI

app = FastAPI(
    title="SecureFlow API",
    description="A secure CI/CD deployment management platform",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SecureFlow",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "SecureFlow"
    }
