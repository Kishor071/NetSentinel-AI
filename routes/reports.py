
from flask import Blueprint, render_template
from database.models import get_all_detections

reports_bp = Blueprint("reports", __name__)


@reports_bp.route("/reports")
def reports():

    detections = get_all_detections()

    total_detections = len(detections)

    total_threats = sum(
        1 for detection in detections
        if detection["is_threat"]
    )

    total_anomalies = sum(
        1 for detection in detections
        if detection["is_anomaly"]
    )

    high_severity = sum(
        1 for detection in detections
        if detection["severity"] == "HIGH"
    )

    medium_severity = sum(
        1 for detection in detections
        if detection["severity"] == "MEDIUM"
    )

    low_severity = sum(
        1 for detection in detections
        if detection["severity"] == "LOW"
    )

    return render_template(
        "reports.html",
        detections=detections,
        total_detections=total_detections,
        total_threats=total_threats,
        total_anomalies=total_anomalies,
        high_severity=high_severity,
        medium_severity=medium_severity,
        low_severity=low_severity
    )
