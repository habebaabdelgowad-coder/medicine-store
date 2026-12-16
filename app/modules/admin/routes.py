from flask import Blueprint, render_template, request

from app.core.database import db_conn
from app.modules.auth.services import register_user

bp = Blueprint("admin", __name__)


@bp.route("/users", methods=["GET", "POST"])
@bp.route("/users.html", methods=["GET", "POST"])
def users():
    conn = db_conn.get_connection()
    if request.method == "POST":
        action = request.form.get("action", "add")
        if action == "delete":
            conn.execute("DELETE FROM users WHERE id = ?", (request.form.get("id"),))
        elif action == "toggle":
            conn.execute(
                "UPDATE users SET is_active = CASE WHEN is_active = 1 THEN 0 ELSE 1 END WHERE id = ?",
                (request.form.get("id"),),
            )
        else:
            name = (request.form.get("name") or "").strip()
            email = (request.form.get("email") or "").strip()
            role = (request.form.get("role") or "Customer").strip()
            if name and email:
                register_user(name, email, "", "Default@123", "", role)
        conn.commit()
    rows = conn.execute("SELECT id, full_name, email, role, is_active FROM users").fetchall()
    conn.close()
    return render_template("admin/users.html", users=[dict(r) for r in rows])


@bp.route("/roles", methods=["GET", "POST"])
@bp.route("/roles.html", methods=["GET", "POST"])
def roles():
    conn = db_conn.get_connection()
    if request.method == "POST":
        action = request.form.get("action", "add")
        if action == "delete":
            conn.execute("DELETE FROM roles WHERE id = ?", (request.form.get("id"),))
        else:
            name = (request.form.get("role") or request.form.get("name") or "").strip()
            perms = (request.form.get("permissions") or "").strip()
            if name and perms:
                conn.execute("INSERT OR IGNORE INTO roles (name, permissions) VALUES (?, ?)", (name, perms))
        conn.commit()
    rows = conn.execute("SELECT * FROM roles").fetchall()
    conn.close()
    return render_template("admin/roles.html", roles=[dict(r) for r in rows])
