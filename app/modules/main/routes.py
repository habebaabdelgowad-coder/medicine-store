from flask import Blueprint, render_template, session

bp = Blueprint("main", __name__)


@bp.route("/")
@bp.route("/index.html")
def index():
    return render_template("main/index.html", user=session.get("user"))
