from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, timezone

from storage.mongo_client import logs_collection, metrics_collection

app = FastAPI()

# --------------------------
# Helpers
# --------------------------

def utc_now():
    return datetime.now(timezone.utc).isoformat()

# --------------------------
# Data Models
# --------------------------

class LogEntry(BaseModel):
    service: str = Field(..., example="auth-service")
    level: str = Field(..., example="INFO")
    message: str = Field(..., example="User login succeeded")
    extra: Optional[dict] = Field(None, example={"user_id": 42})

class MetricsEntry(BaseModel):
    cpu: float = Field(..., ge=0.0, le=100.0, example=32.5)
    memory: float = Field(..., ge=0.0, le=100.0, example=68.1)
    disk: float = Field(..., ge=0.0, le=100.0, example=45.2)
    network_in: float = Field(..., ge=0.0, example=12000)
    network_out: float = Field(..., ge=0.0, example=18000)

# --------------------------
# Endpoints
# --------------------------

@app.post("/logs")
def receive_log(entry: LogEntry):
    record = entry.dict()
    record["timestamp"] = utc_now()
    logs_collection.insert_one(record)
    return {"status": "stored"}

@app.post("/metrics")
def receive_metrics(entry: MetricsEntry):
    record = entry.dict()
    record["timestamp"] = utc_now()
    metrics_collection.insert_one(record)
    return {"status": "stored"}
