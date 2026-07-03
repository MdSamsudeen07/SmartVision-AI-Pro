from flask import Blueprint, Response

from services.recognition_service import (
    generate_recognition_frames
)

recognition_bp = Blueprint(
    "recognition",
    __name__
)


@recognition_bp.route("/recognition")
def recognition():

    return Response(
        generate_recognition_frames(),
        mimetype=
        "multipart/x-mixed-replace; boundary=frame"
    )