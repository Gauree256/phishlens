from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="PhishLens")


@app.get("/health")
def health():
    return {"status": "ok"}


class UrlRequest(BaseModel):
    url: str = Field(min_length=1, max_length=2000)


@app.post("/api/v1/scan/url")
def scan_url(req: UrlRequest):
    return {
        "score": 50,
        "band": "suspicious",
        "reasons": [],
        "model_version": "fake-0",
    }
