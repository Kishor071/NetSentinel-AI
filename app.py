from flask import Flask, redirect, url_for
from config import Config
from routes.detections import detection_bp
from routes.dashboard import dashboard_bp
from routes.traffic import traffic_bp
from routes.threats import threats_bp
from routes.anomalies import anomalies_bp
from routes.alerts import alerts_bp
from routes.reports import reports_bp

app = Flask(__name__)

app.config.from_object(Config)
app.register_blueprint(detection_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(traffic_bp)
app.register_blueprint(threats_bp)
app.register_blueprint(anomalies_bp)
app.register_blueprint(alerts_bp)
app.register_blueprint(reports_bp)


@app.route("/")
def home():
    return redirect(url_for("dashboard.dashboard"))

if __name__ == "__main__":
    app.run(debug=True)

