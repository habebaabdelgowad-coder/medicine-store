from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from app.core.database import db_conn

bp = Blueprint("allergies", __name__)


@bp.route("/allergies", methods=["GET", "POST"])
@bp.route("/allergies.html", methods=["GET", "POST"])
def allergies():
    user = session.get("user")
    current_allergies = user.get("allergies", "") if user else session.get("guest_allergies", "")

    if request.method == "POST":
        if request.form.get("no_allergies"):
            new_allergies = ""
        else:
            selected = request.form.getlist("allergies")
            other = (request.form.get("other_allergies") or "").strip()
            parts = [a.strip() for a in selected + ([other] if other else []) if a.strip()]
            new_allergies = ", ".join(parts)

        if user:
            conn = db_conn.get_connection()
            conn.execute("UPDATE users SET allergies = ? WHERE id = ?", (new_allergies, user["id"]))
            conn.commit()
            conn.close()
            user["allergies"] = new_allergies
            session["user"] = user
        else:
            session["guest_allergies"] = new_allergies

        flash("Allergies saved.", "success")
        return redirect(url_for("cart.cart"))

    return render_template("allergies/allergies.html", current_allergies=current_allergies)
