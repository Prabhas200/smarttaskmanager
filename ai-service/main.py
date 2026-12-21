from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SmartTask AI Service",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "SmartTask Python Service"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "success",
        "message": "Python AI Service is working"
    }


@app.get("/api/analytics")
def task_analytics():
    return {
        "total_tasks": 10,
        "completed_tasks": 6,
        "pending_tasks": 4,
        "completion_rate": 60
    }