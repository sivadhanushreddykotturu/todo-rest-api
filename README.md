# To-Do REST API (no dependencies)

A tiny REST API for to-do items built on Python's standard library only. Data is persisted to `todos.json`.

## Run
```bash
python server.py
# then:
curl http://localhost:8000/todos
curl -X POST http://localhost:8000/todos -d '{"title":"learn SQL"}'
```

## Endpoints
| Method | Path | Action |
|---|---|---|
| GET | /todos | list |
| POST | /todos | add `{title}` |
| DELETE | /todos/{id} | remove |
