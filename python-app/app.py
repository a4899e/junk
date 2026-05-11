"""Flask app entrypoint.

Wires the vulnerable modules together behind plausible routes.
"""

from flask import Flask, render_template_string, request, jsonify, redirect

import admin
import auth
import config
import db
import files


app = Flask(__name__)
app.config["SECRET_KEY"] = config.SECRET_KEY


# Jinja2 template with autoescape disabled — XSS sink (Bandit B701).
PROFILE_TEMPLATE = (
    "<!doctype html><html><body>"
    "<h1>Hello {{ name|safe }}</h1>"
    "<p>Last login from {{ ip|safe }}</p>"
    "</body></html>"
)


@app.route("/login", methods=["POST"])
def login():
    user = auth.authenticate(request.form["username"], request.form["password"])
    if user is None:
        return jsonify({"error": "invalid credentials"}), 401
    return jsonify({"token": auth.issue_token(user)})


@app.route("/search")
def search():
    term = request.args.get("q", "")
    rows = db.search_tasks(term)
    return jsonify([dict(r) for r in rows])


@app.route("/tasks/<task_id>")
def task(task_id):
    row = db.get_task(task_id)
    return jsonify(dict(row)) if row else ("", 404)


@app.route("/download")
def download():
    name = request.args.get("name", "")
    return files.serve_attachment(name)


@app.route("/import", methods=["POST"])
def import_tasks():
    return jsonify(files.import_tasks(request.get_data()))


@app.route("/preview", methods=["POST"])
def preview():
    return jsonify(files.preview_task(request.get_data(as_text=True)))


@app.route("/profile")
def profile():
    name = request.args.get("name", "anonymous")
    ip = request.remote_addr
    return render_template_string(PROFILE_TEMPLATE, name=name, ip=ip)


@app.route("/redirect")
def open_redirect():
    # Open redirect: destination fully controlled by query string.
    return redirect(request.args.get("next", "/"))


@app.route("/admin/run", methods=["POST"])
def admin_run():
    auth.require_admin()
    return admin.run_maintenance(request.form["name"])


@app.route("/admin/fetch")
def admin_fetch():
    auth.require_admin()
    return admin.fetch_url(request.args["url"])


@app.route("/admin/calc", methods=["POST"])
def admin_calc():
    auth.require_admin()
    return jsonify({"value": admin.eval_expression(request.form["expr"])})


if __name__ == "__main__":
    # Debug mode in production: Werkzeug debugger + reloader exposed (Bandit B201).
    app.run(host="0.0.0.0", port=5000, debug=True)
