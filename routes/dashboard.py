from flask import Blueprint, render_template

from database.models import get_dashboard_stats, get_recent_detections


dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
def dashboard():

    stats = get_dashboard_stats()
    recent_detections = get_recent_detections()

    return render_template(
        "dashboard.html",
        stats=stats,
        recent_detections=recent_detections
    )