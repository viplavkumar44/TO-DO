# Todo App

A small Flask todo app with local JSON persistence.

## Features

- Add, edit, complete, and delete tasks.
- Filter by all, active, or completed tasks.
- Complete all active tasks in one click.
- Clear completed tasks.
- Responsive, self-contained styling with no CDN dependency.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

To run with Flask debug mode:

```powershell
$env:FLASK_DEBUG = "1"
python app.py
```

Todos are stored in `todos.json`.

# TO-DO
