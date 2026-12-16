from flask import current_app, session


def get_cart():
    return session.setdefault("cart", [])


def cart_totals(items):
    subtotal = sum(i["price"] * i["qty"] for i in items)
    delivery = current_app.config["DELIVERY_FEE"] if items else 0.0
    return subtotal, delivery, subtotal + delivery
