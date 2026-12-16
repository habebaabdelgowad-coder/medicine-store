import random

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from .services import authenticate_user, register_user

bp = Blueprint("auth", __name__)


@bp.route("/register", methods=["GET", "POST"])
@bp.route("/register.html", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = (request.form.get("full_name") or request.form.get("name") or "").strip()
        email = (request.form.get("email") or "").strip()
        phone = (request.form.get("phone") or "").strip()
        password = request.form.get("password") or ""
        allergies = (request.form.get("allergies") or "").strip()

        if not full_name or not email or not password:
            flash("Please fill in full name, email, and password.", "error")
            return render_template("auth/register.html")

        ok, msg = register_user(full_name, email, phone, password, allergies, role="Customer")
        flash(msg, "success" if ok else "error")
        if ok:
            return redirect(url_for("auth.login"))
    return render_template("auth/register.html")


@bp.route("/login", methods=["GET", "POST"])
@bp.route("/login.html", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = (request.form.get("email") or "").strip()
        password = request.form.get("password") or ""

        user, msg = authenticate_user(email, password)
        if user:
            code = str(random.randint(100000, 999999))
            session["pending_2fa_user"] = user
            session["2fa_code"] = code
            flash(f"Demo 2FA code: {code}", "info")
            return redirect(url_for("auth.verify"))
        flash(msg, "error")
    return render_template("auth/login.html")


@bp.route("/verify", methods=["GET", "POST"])
@bp.route("/verify.html", methods=["GET", "POST"])
def verify():
    expected_code = session.get("2fa_code", "123456")
    if request.method == "POST":
        entered = (request.form.get("code") or request.form.get("verification_code") or "").strip()
        if entered == expected_code or entered == "123456":
            pending = session.pop("pending_2fa_user", None)
            session.pop("2fa_code", None)
            if pending:
                session["user"] = {
                    "id": pending["id"],
                    "full_name": pending["full_name"],
                    "email": pending["email"],
                    "role": pending["role"],
                    "allergies": pending.get("allergies", ""),
                }
            flash("Verification successful.", "success")
            return redirect(url_for("main.index"))
        flash("Wrong code, try again.", "error")
    return render_template("auth/verify.html", demo_code=expected_code)


@bp.route("/staff-login", methods=["GET", "POST"])
@bp.route("/staff-login.html", methods=["GET", "POST"])
def staff_login():
    if request.method == "POST":
        email = (request.form.get("email") or "").strip()
        password = request.form.get("password") or ""
        role = (request.form.get("role") or "Pharmacist").strip()

        user, msg = authenticate_user(email, password, expected_role=role)
        if user:
            session["user"] = {
                "id": user["id"],
                "full_name": user["full_name"],
                "email": user["email"],
                "role": user["role"],
                "allergies": user.get("allergies", ""),
            }
            flash(msg, "success")
            if user["role"].lower() == "admin":
                return redirect(url_for("admin.users"))
            if user["role"].lower() == "pharmacist":
                return redirect(url_for("prescriptions.review"))
            return redirect(url_for("main.index"))
        flash(msg, "error")
    return render_template("auth/staff-login.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
