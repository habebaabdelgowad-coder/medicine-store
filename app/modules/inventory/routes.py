from flask import Blueprint, flash, render_template, request

from app.core.database import db_conn

bp = Blueprint("inventory", __name__)


@bp.route("/availability", methods=["GET", "POST"])
@bp.route("/availability.html", methods=["GET", "POST"])
def availability():
    conn = db_conn.get_connection()
    if request.method == "POST":
        for key, val in request.form.items():
            if key.startswith("status_"):
                med_id = key.replace("status_", "")
                conn.execute("UPDATE medicines SET status = ? WHERE id = ?", (val, med_id))
        conn.commit()
        flash("Availability updated (demo).", "success")
    rows = conn.execute("SELECT * FROM medicines").fetchall()
    conn.close()
    return render_template("inventory/availability.html", medicines=[dict(r) for r in rows])


@bp.route("/inventory", methods=["GET", "POST"])
@bp.route("/inventory.html", methods=["GET", "POST"])
def inventory():
    conn = db_conn.get_connection()
    if request.method == "POST":
        action = request.form.get("action", "add")
        if action == "delete":
            conn.execute("DELETE FROM medicines WHERE id = ?", (request.form.get("id"),))
        elif action == "edit":
            price = float(request.form.get("price") or 0)
            stock = int(request.form.get("stock") or 0)
            conn.execute("UPDATE medicines SET price = ?, stock = ? WHERE id = ?",
                         (price, stock, request.form.get("id")))
        else:
            name = (request.form.get("name") or request.form.get("medicine") or "").strip()
            price = float(request.form.get("price") or 0)
            stock = int(request.form.get("stock") or 0)
            if name:
                conn.execute(
                    "INSERT OR IGNORE INTO medicines (name, active_ingredient, price, stock, status) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (name, name, price, stock, "In stock" if stock > 0 else "Out of stock"),
                )
        conn.commit()
    rows = conn.execute("SELECT * FROM medicines").fetchall()
    conn.close()
    return render_template("inventory/inventory.html", medicines=[dict(r) for r in rows])
