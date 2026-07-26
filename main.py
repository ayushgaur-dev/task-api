from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="Task API", version="1.0")


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    # The spec wants {"error": "..."} rather than FastAPI's default {"detail": "..."}
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})


class Task(BaseModel):
    id: int
    title: str
    done: bool = False


# Our "database" — just a list living in memory. Resets every time the server restarts.
tasks: list[Task] = [
    Task(id=1, title="Buy milk", done=False),
    Task(id=2, title="Walk the dog", done=True),
    Task(id=3, title="Write README", done=False),
]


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


@app.get("/tasks", tags=["tasks"], description="List every task.")
def list_tasks():
    return tasks


@app.get("/tasks/{task_id}", tags=["tasks"], description="Get a single task by id.")
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")
