from flask import Blueprint, flash, redirect, render_template, session, url_for

from app.core.database import db_conn
from app.core.events import event_subject
from app.modules.allergies.services import check_allergy_conflict

from .services import cart_totals, get_cart

bp = Blueprint("cart", __name__)


@bp.route("/cart/add/<int:med_id>")
def add_to_cart(med_id):
    conn = db_conn.get_connection()
    med = conn.execute("SELECT * FROM medicines WHERE id = ?", (med_id,)).fetchone()
    conn.close()

    if med:
        cart = get_cart()
        for item in cart:
            if item["id"] == med["id"]:
                item["qty"] += 1
                break
        else:
            cart.append({
                "id": med["id"],
                "name": med["name"],
                "active_ingredient": med["active_ingredient"],
                "price": float(med["price"]),
                "qty": 1,
            })
        session["cart"] = cart
        flash(f"Added {med['name']} to cart.", "success")
    return redirect(url_for("cart.cart"))


@bp.route("/cart")
@bp.route("/cart.html")
def cart():
    items = get_cart()
    user = session.get("user")
    user_allergies = user.get("allergies", "") if user else session.get("guest_allergies", "")

    warnings = []
    for item in items:
        conflict = check_allergy_conflict(item["name"], item.get("active_ingredient", ""), user_allergies)
        if conflict:
            warnings.append(f"Allergy warning: '{item['name']}' conflicts with your recorded allergy ({conflict}).")
            event_subject.notify("allergy_conflict", {"medicine": item["name"], "allergy": conflict})

    subtotal, delivery, total = cart_totals(items)
    return render_template(
        "cart/cart.html",
        items=items, subtotal=subtotal, delivery=delivery, total=total, warnings=warnings,
    )
