# python-app

Intentionally vulnerable Flask app. See the top-level `SECURITY-NOTICE.md`.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
FLASK_APP=app.py flask run
```

Endpoints (all unauthenticated unless noted):

| Method | Path | What it does |
| --- | --- | --- |
| POST | `/login` | Username + password login |
| GET  | `/search` | Search tasks by title |
| GET  | `/tasks/<id>` | Fetch a task |
| GET  | `/download` | Download an attachment |
| POST | `/import` | Import tasks from a serialized blob |
| POST | `/preview` | Render a YAML task preview |
| GET  | `/profile` | Render the current user profile |
| POST | `/admin/run` | Run a maintenance command (admin) |
| GET  | `/admin/fetch` | Fetch a URL for the admin diagnostics page |
| POST | `/admin/eval` | Evaluate a small expression (admin) |
