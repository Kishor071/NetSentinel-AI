
from flask import Blueprint, render_template
from database.models import get_all_detections

anomalies_bp = Blueprint("anomalies", __name__)


@anomalies_bp.route("/anomalies")
def anomalies():

    all_detections = get_all_detections()

    # Show only records identified as anomalies
    anomaly_records = [
        detection for detection in all_detections
        if detection["is_anomaly"]
    ]

    return render_template(
        "anomalies.html",
        anomaly_records=anomaly_records
    )
