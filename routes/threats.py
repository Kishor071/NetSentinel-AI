
from flask import Blueprint, render_template
from database.models import get_all_detections

threats_bp = Blueprint("threats", __name__)


@threats_bp.route("/threats")
def threats():

    all_detections = get_all_detections()

    # Show only records identified as threats
    threat_records = [
        detection for detection in all_detections
        if detection["is_threat"]
    ]

    return render_template(
        "threats.html",
        threat_records=threat_records
    )
