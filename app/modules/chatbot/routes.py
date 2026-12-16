from flask import Blueprint, render_template

bp = Blueprint("chatbot", __name__)


@bp.route("/chatbot")
@bp.route("/chatbot.html")
def chatbot():
    return render_template("chatbot/chatbot.html")
