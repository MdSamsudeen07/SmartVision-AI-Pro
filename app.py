from flask import Flask
from flask import send_from_directory
from database.db import init_db
from routes.profile_routes import profile_bp
from routes.student_routes import student_bp
from routes.train_routes import train_bp
from routes.recognition_routes import recognition_bp
from routes.attendance_routes import attendance_bp
from routes.dashboard_routes import dashboard_bp
from routes.report_routes import report_bp
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.student_auth_routes import student_auth_bp
from routes.api_routes import api_bp
from routes.attendance_routes import attendance_bp
from routes.intruder_routes import intruder_bp



app = Flask(__name__)

app.secret_key = "smartvision_secret"

# =====================================
# DATABASE
# =====================================

init_db()

# =====================================
# BLUEPRINTS

app.register_blueprint(student_bp)
app.register_blueprint(train_bp)
app.register_blueprint(recognition_bp)
app.register_blueprint(attendance_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(report_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(
    student_auth_bp
)
app.register_blueprint(api_bp)
app.register_blueprint(intruder_bp)

# =====================================
# HOME
# =====================================
@app.route("/")
def home():

    return """
    <h1>SmartVision AI Pro</h1>

    <br>

    <a href='/dashboard'>Dashboard</a>

    <br><br>

    <a href='/students'>Student Management</a>

    <br><br>

    <a href='/attendance'>Attendance History</a>

    <br><br>

    <a href='/recognition'>Start Recognition</a>
    """
# =====================================
# RUN APP
# =====================================

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
    
print(app.url_map)
