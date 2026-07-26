from fastapi import FastAPI

app = FastAPI(title="Task API", version="1.0")


@app.get("/", tags=["meta"], description="Describes this API and its endpoints.")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }


@app.get("/health", tags=["meta"], description="Health check — returns ok if the server is alive.")
def health():
    return {"status": "ok"}
