from pathlib import Path
import csv
from fastapi import FastAPI, HTTPException

PROJECT_ROOT = Path.cwd()

INCIDENTS_PATH = PROJECT_ROOT / "data" / "incidents" / "incidents.csv"
METRICS_PATH = PROJECT_ROOT / "data" / "metrics" / "system_metrics.csv"
LOGS_PATH = PROJECT_ROOT / "data" / "logs" / "server_logs.txt"
RUNBOOKS_PATH = PROJECT_ROOT / "data" / "runbooks" / "it_runbooks.txt"

api = FastAPI(
    title="OpsPilot AI API",
    description="Local API for synthetic IT incident data",
    version="1.0"
)


def read_csv_file(path):
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"File not found: {path.name}")

    with open(path, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


@api.get("/health")
def health_check():
    return {"status": "healthy", "project": "OpsPilot AI"}


@api.get("/incidents")
def get_incidents():
    return read_csv_file(INCIDENTS_PATH)


@api.get("/incidents/{incident_id}")
def get_incident(incident_id: str):
    incidents = read_csv_file(INCIDENTS_PATH)

    for incident in incidents:
        if incident.get("Incident_ID") == incident_id:
            return incident

    raise HTTPException(status_code=404, detail="Incident not found")


@api.get("/metrics/{incident_id}")
def get_metrics(incident_id: str):
    metrics = read_csv_file(METRICS_PATH)

    for metric in metrics:
        if metric.get("Incident_ID") == incident_id:
            return metric

    raise HTTPException(status_code=404, detail="Metrics not found")


@api.get("/logs/{incident_id}")
def get_logs(incident_id: str):
    if not LOGS_PATH.exists():
        raise HTTPException(status_code=404, detail="Logs file not found")

    with open(LOGS_PATH, "r", encoding="utf-8") as file:
        matching_logs = [
            line.strip()
            for line in file
            if incident_id in line
        ]

    return {"incident_id": incident_id, "logs": matching_logs}


@api.get("/runbooks")
def get_runbooks():
    if not RUNBOOKS_PATH.exists():
        raise HTTPException(status_code=404, detail="Runbooks file not found")

    return {"runbooks": RUNBOOKS_PATH.read_text(encoding="utf-8")}