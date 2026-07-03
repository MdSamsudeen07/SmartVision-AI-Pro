from flask import Blueprint, jsonify
from services.train_model import train_model

train_bp = Blueprint("train", __name__)

@train_bp.route("/train")
def train_face_model():

    try:
        train_model()

        return jsonify({
            "status": "success",
            "message": "Face model trained successfully"
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        })