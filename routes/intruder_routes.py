from flask import Blueprint, render_template, send_from_directory
import sqlite3
import os
intruder_bp = Blueprint(
    "intruder",
    __name__
)

DB_NAME = "database/smartvision.db"


@intruder_bp.route("/intruders")
def intruders():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        image_path,
        timestamp
    FROM intruders
    ORDER BY timestamp DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "intruders.html",
        records=records
    )
import os

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

@intruder_bp.route("/intruders/<filename>")
def intruder_image(filename):

    return send_from_directory(
        os.path.join(BASE_DIR, "intruders"),
        filename
    )