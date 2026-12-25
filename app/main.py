from fastapi import FastAPI

app = FastAPI(title="PhishLens")


@app.get("/health")
def health():
    return {"status": "ok"}