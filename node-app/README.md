# node-app

Intentionally vulnerable Express API. See the top-level `SECURITY-NOTICE.md`.

```bash
npm install
node server.js
```

| Method | Path | What it does |
| --- | --- | --- |
| POST | `/login` | Username + password login |
| GET  | `/search` | Search tasks |
| GET  | `/tasks/:id` | Fetch a task |
| GET  | `/download` | Download an attachment |
| POST | `/import` | Import a serialized blob |
| GET  | `/profile` | Render the profile page |
| GET  | `/redirect` | Convenience redirect |
| POST | `/admin/run` | Run a maintenance command (admin) |
| GET  | `/admin/fetch` | Proxy fetch a URL (admin) |
| POST | `/admin/calc` | Server-side expression evaluator (admin) |
