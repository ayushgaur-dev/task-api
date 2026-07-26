# Task API

A small in-memory CRUD API for managing tasks, built with **Python + FastAPI** as a learning project (six stages: hello-world → root/health → read → create → update/delete → Swagger docs → publish).

Data lives in a Python list in memory — it resets every time the server restarts. There's no database here on purpose; the goal was to learn the HTTP/REST layer first.

## How to run it

One-time setup:

```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn main:app --reload --port 8000
```

The API is now live at `http://localhost:8000/`, and interactive Swagger docs are at `http://localhost:8000/docs`.

## Endpoints

| Method | Path         | Description                              | Success | Error cases |
|--------|--------------|-------------------------------------------|---------|-------------|
| GET    | `/`          | Describes the API                         | 200     | —           |
| GET    | `/health`    | Health check                              | 200     | —           |
| GET    | `/tasks`     | List all tasks                            | 200     | —           |
| GET    | `/tasks/{id}`| Get one task                              | 200     | 404 if not found |
| POST   | `/tasks`     | Create a task (body: `{"title": "..."}`)  | 201     | 400 if `title` missing/empty |
| PUT    | `/tasks/{id}`| Update a task's `title` and/or `done`     | 200     | 404 if not found, 400 if body empty/invalid |
| DELETE | `/tasks/{id}`| Delete a task                             | 204     | 404 if not found |

## Example: GET a single task

```
$ curl -i http://localhost:8000/tasks/1
HTTP/1.1 200 OK
date: Sun, 26 Jul 2026 04:59:18 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":1,"title":"Buy milk","done":false}
```

## Swagger UI

FastAPI generates interactive docs automatically from the code — no extra files needed. Visit `http://localhost:8000/docs`, expand any endpoint, hit **Try it out**, and you can run the full CRUD cycle (create, list, update, delete) straight from the browser.

> 📸 *Add your own screenshot of `/docs` here after running the server locally, e.g. `![Swagger UI](swagger_screenshot.png)`.*

## Project structure

```
task-api/
├── main.py           # the whole app: models, in-memory data, all 7 endpoints
├── requirements.txt  # fastapi, uvicorn, pydantic
└── README.md
```

## Notes on design choices

- Task validation: `title` must be present and non-empty on create; on update at least one of `title`/`done` must be supplied.
- Error responses use `{"error": "..."}` (FastAPI's default is `{"detail": "..."}` — overridden with a custom exception handler in `main.py`).
- IDs are assigned as `max(existing ids) + 1`, so they stay unique even after deletes.
