from flask import Blueprint, render_template, request

from app.core.database import db_conn

bp = Blueprint("catalog", __name__)


@bp.route("/search")
@bp.route("/search.html")
def search():
    q = (request.args.get("q") or request.args.get("query") or "").strip()
    conn = db_conn.get_connection()
    if q:
        rows = conn.execute(
            "SELECT * FROM medicines WHERE name LIKE ? OR active_ingredient LIKE ?",
            (f"%{q}%", f"%{q}%"),
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM medicines").fetchall()
    conn.close()
    return render_template("catalog/search.html", medicines=[dict(r) for r in rows], query=q)


@bp.route("/medicine")
@bp.route("/medicine.html")
def medicine():
    med_id = request.args.get("id")
    name = request.args.get("name")
    conn = db_conn.get_connection()
    row = None
    if med_id:
        row = conn.execute("SELECT * FROM medicines WHERE id = ?", (med_id,)).fetchone()
    elif name:
        row = conn.execute("SELECT * FROM medicines WHERE name = ?", (name,)).fetchone()
    if not row:
        row = conn.execute("SELECT * FROM medicines LIMIT 1").fetchone()
    conn.close()
    return render_template("catalog/medicine.html", medicine=dict(row) if row else None)
