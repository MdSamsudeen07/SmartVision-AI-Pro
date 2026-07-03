from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    session
)

import sqlite3

auth_bp = Blueprint(
    "auth",
    __name__
)

DB_NAME = "database/smartvision.db"

@auth_bp.route("/login")
def login():
    return render_template("login.html")