
from flask import Blueprint, render_template
from database.models import get_all_detections

alerts_bp = Blueprint("alerts", __name__)


@alerts_bp.route("/alerts")
def alerts():

    all_detections = get_all_detections()

    # Show only records identified as security threats
    alert_records = [
        detection for detection in all_detections
        if detection["is_threat"]
    ]

    return render_template(
        "alerts.html",
        alert_records=alert_records
    )
