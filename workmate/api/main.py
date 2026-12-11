from fastapi import FastAPI

app = FastAPI(title="WorkMate")


@app.get("/health")
def health_check():
    return {"status": "ok"}
