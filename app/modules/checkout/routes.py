from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.core.database import db_conn
from app.modules.cart.services import cart_totals, get_cart

from .payment import CashOnDeliveryPayment, CreditCardPayment, PaymentProcessor

bp = Blueprint("checkout", __name__)


@bp.route("/checkout", methods=["GET", "POST"])
@bp.route("/checkout.html", methods=["GET", "POST"])
def checkout():
    items = get_cart()
    _, _, total = cart_totals(items)

    if request.method == "POST":
        if not items:
            flash("No payment yet. Go to your cart first.", "error")
            return redirect(url_for("checkout.result"))

        recipient = (request.form.get("recipient_name") or "Customer").strip()
        address = (request.form.get("address") or "").strip()
        city = (request.form.get("city") or "").strip()
        phone = (request.form.get("phone") or "").strip()
        payment_method = (request.form.get("payment_method") or "Credit card").strip()
        demo_result = (request.form.get("demo_result") or "Successful").strip()

        strategy = CashOnDeliveryPayment() if "cash" in payment_method.lower() else CreditCardPayment()
        paid, pay_msg = PaymentProcessor(strategy).process_payment(total, demo_result)

        if not paid:
            flash(pay_msg, "error")
            return render_template("checkout/checkout.html", total=total)

        conn = db_conn.get_connection()
        count = conn.execute("SELECT COUNT(*) AS cnt FROM orders").fetchone()["cnt"]
        order_code = f"OM-{1001 + count}"
        user = session.get("user")
        conn.execute(
            "INSERT INTO orders (order_code, user_id, customer_name, recipient_name, address, city, "
            "phone, payment_method, total_amount, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                order_code,
                user["id"] if user else None,
                user["full_name"] if user else recipient,
                recipient, address, city, phone, payment_method, total, "Preparing",
            ),
        )
        conn.commit()
        conn.close()

        session["cart"] = []
        flash(f"Order {order_code} placed! {pay_msg}", "success")
        return redirect(url_for("orders.orders"))

    return render_template("checkout/checkout.html", total=total)


@bp.route("/result")
@bp.route("/result.html")
def result():
    return render_template("checkout/result.html")
