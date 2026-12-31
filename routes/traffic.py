
from flask import Blueprint, render_template

from database.models import get_all_detections


traffic_bp = Blueprint("traffic", __name__)


@traffic_bp.route("/traffic")
def traffic():

    traffic_records = get_all_detections()

    return render_template(
        "traffic.html",
        traffic_records=traffic_records
    )
