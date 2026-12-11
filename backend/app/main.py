from fastapi import FastAPI

app = FastAPI(
    title="Car Wash Management Platform",
    description="AI-powered car wash management backend",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "Car Wash Management Platform",
        "status": "running",
        "environment": "local"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
