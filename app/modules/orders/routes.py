from flask import Blueprint, render_template

from app.core.database import db_conn

bp = Blueprint("orders", __name__)


@bp.route("/orders")
@bp.route("/orders.html")
def orders():
    conn = db_conn.get_connection()
    rows = conn.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("orders/orders.html", orders=[dict(r) for r in rows])


@bp.route("/monitor")
@bp.route("/monitor.html")
def monitor():
    conn = db_conn.get_connection()
    rows = conn.execute("SELECT * FROM orders ORDER BY id ASC").fetchall()
    conn.close()
    return render_template("orders/monitor.html", orders=[dict(r) for r in rows])
