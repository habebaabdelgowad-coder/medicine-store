import os

from flask import Blueprint, current_app, flash, render_template, request, session
from werkzeug.utils import secure_filename

from app.core.database import db_conn

bp = Blueprint("prescriptions", __name__)


@bp.route("/prescription", methods=["GET", "POST"])
@bp.route("/prescription.html", methods=["GET", "POST"])
def prescription():
    scan_result = None
    if request.method == "POST":
        file = request.files.get("prescription_file") or request.files.get("file")
        filename = "demo_prescription.png"
        if file and file.filename:
            filename = secure_filename(file.filename)
            file.save(os.path.join(current_app.config["UPLOAD_FOLDER"], filename))

        user = session.get("user")
        user_allergies = (user.get("allergies", "") if user else "").lower()
        conflict_found = "penicillin" in user_allergies or "amoxicillin" in user_allergies

        scan_result = {
            "filename": filename,
            "items": [
                "Amoxicillin 500 mg: found",
                "Brand X: unavailable, alternative suggested: Brand Y",
            ],
            "allergy_conflict": conflict_found,
            "status": "Under review",
        }

        conn = db_conn.get_connection()
        conn.execute(
            "INSERT INTO prescriptions (user_id, filename, detected_items, allergy_conflict, status) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                user["id"] if user else None,
                filename,
                "Amoxicillin 500 mg, Brand X -> Brand Y",
                1 if conflict_found else 0,
                "Under review",
            ),
        )
        conn.commit()
        conn.close()
        flash("Sent to the pharmacist. Status: Under review.", "info")

    return render_template("prescriptions/prescription.html", scan_result=scan_result)


@bp.route("/review", methods=["GET", "POST"])
@bp.route("/review.html", methods=["GET", "POST"])
def review():
    conn = db_conn.get_connection()
    if request.method == "POST":
        presc_id = request.form.get("id")
        new_status = request.form.get("status", "Approved")
        if presc_id:
            conn.execute("UPDATE prescriptions SET status = ? WHERE id = ?", (new_status, presc_id))
            conn.commit()
    rows = conn.execute("SELECT * FROM prescriptions ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("prescriptions/review.html", prescriptions=[dict(r) for r in rows])
