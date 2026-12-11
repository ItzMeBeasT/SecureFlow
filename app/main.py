
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(
    title="SecureFlow API",
    version="0.1.0"
)

# Data model
class DeploymentCreate(BaseModel):
    application: str
    version: str
    environment: str


# Temporary in-memory storage
deployments = []


@app.get("/")
def home():
    return {"message": "Welcome to SecureFlow"}


@app.get("/health")
def health():
    return {"status": "healthy"}


# Retrieve all deployments
@app.get("/deployments")
def get_deployments():
    return deployments


# Register a new deployment
@app.post(
    "/deployments",
    status_code=status.HTTP_201_CREATED
)
def create_deployment(deployment: DeploymentCreate):

    new_deployment = {
        "id": len(deployments) + 1,
        "application": deployment.application,
        "version": deployment.version,
        "environment": deployment.environment,
        "status": "pending"
    }

    deployments.append(new_deployment)

    return new_deployment


# Retrieve one deployment
@app.get("/deployments/{deployment_id}")
def get_deployment(deployment_id: int):

    for deployment in deployments:
        if deployment["id"] == deployment_id:
            return deployment

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Deployment not found"
    )

