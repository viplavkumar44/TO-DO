from flask import Flask, render_template, request, redirect, url_for
import json
import os
from uuid import uuid4

BASE_DIR = os.path.dirname(__file__)
DATA_FILE = os.path.join(BASE_DIR, "todos.json")
VALID_FILTERS = {"all", "active", "completed"}

def load_todos():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            todos = json.load(f)
            return todos if isinstance(todos, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_todos(todos):
    os.makedirs(BASE_DIR, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def visible_todos(todos, current_filter):
    if current_filter == "active":
        return [todo for todo in todos if not todo.get("done", False)]
    if current_filter == "completed":
        return [todo for todo in todos if todo.get("done", False)]
    return todos

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route('/', methods=["GET"])
def index():
    current_filter = request.args.get("filter", "all").lower()
    if current_filter not in VALID_FILTERS:
        current_filter = "all"

    todos = load_todos()
    active_count = sum(1 for todo in todos if not todo.get("done", False))
    completed_count = len(todos) - active_count

    return render_template(
        "index.html",
        todos=visible_todos(todos, current_filter),
        total_count=len(todos),
        active_count=active_count,
        completed_count=completed_count,
        current_filter=current_filter,
    )

@app.route('/add', methods=['POST'])
def add():
    text = request.form.get('text', '').strip()
    if text:
        todos = load_todos()
        todos.append({ 'id': str(uuid4()), 'text': text, 'done': False })
        save_todos(todos)
    return redirect(url_for('index', filter=request.form.get("filter", "all")))

@app.route('/toggle/<id>', methods=['POST'])
def toggle(id):
    todos = load_todos()
    for t in todos:
        if t.get('id') == id:
            t['done'] = not t.get('done', False)
            break
    save_todos(todos)
    return redirect(url_for('index', filter=request.form.get("filter", "all")))

@app.route('/delete/<id>', methods=['POST'])
def delete(id):
    todos = load_todos()
    todos = [t for t in todos if t.get('id') != id]
    save_todos(todos)
    return redirect(url_for('index', filter=request.form.get("filter", "all")))

@app.route('/edit/<id>', methods=['POST'])
def edit(id):
    text = request.form.get("text", "").strip()
    todos = load_todos()
    for todo in todos:
        if todo.get("id") == id and text:
            todo["text"] = text
            break
    save_todos(todos)
    return redirect(url_for('index', filter=request.form.get("filter", "all")))

@app.route('/clear-completed', methods=['POST'])
def clear_completed():
    todos = [todo for todo in load_todos() if not todo.get("done", False)]
    save_todos(todos)
    return redirect(url_for('index', filter="all"))

@app.route('/complete-all', methods=['POST'])
def complete_all():
    todos = load_todos()
    for todo in todos:
        todo["done"] = True
    save_todos(todos)
    return redirect(url_for('index', filter=request.form.get("filter", "all")))

if __name__ == '__main__':
    debug = os.environ.get("FLASK_DEBUG", "").lower() in {"1", "true", "yes"}
    app.run(debug=debug, host='127.0.0.1', port=5000)
