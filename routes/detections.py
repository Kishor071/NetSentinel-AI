
from flask import Blueprint, request, jsonify

from database.models import save_detection


detection_bp = Blueprint("detections", __name__)


@detection_bp.route("/api/detections", methods=["POST"])
def receive_detection():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "No detection data received"
        }), 400

    try:
        save_detection(data)

        return jsonify({
            "message": "Detection saved successfully"
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500



@detection_bp.route("/api/detections", methods=["GET"])
def get_detections():

    try:
        from database.models import get_all_detections

        detections = get_all_detections()

        for detection in detections:
            detection["timestamp"] = detection["timestamp"].isoformat()
            detection["rf_confidence"] = float(detection["rf_confidence"])

        return jsonify({
            "total": len(detections),
            "detections": detections
        }), 200

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500
