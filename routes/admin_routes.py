from flask import Blueprint, render_template, request, redirect, session
import sqlite3

admin_bp = Blueprint(
    "admin",
    __name__
)

DB_NAME = "database/smartvision.db"


@admin_bp.route("/admin/login")
def admin_login():

    return render_template(
        "admin/admin_login.html"
    )
    
@admin_bp.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect("/admin/login")


@admin_bp.route("/admin/auth", methods=["POST"])
def admin_auth():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM admins
        WHERE username = ?
        AND password = ?
    """, (username, password))

    admin = cursor.fetchone()

    conn.close()

    if admin:

        session["admin"] = username

        return redirect("/dashboard")

    return """
        <h3>Invalid Username or Password</h3>
        <a href='/admin/login'>Try Again</a>
    """