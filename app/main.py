from fastapi import FastAPI
from app.db import init_db

app = FastAPI(title="OpsTriage API", version="0.1.0")


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}