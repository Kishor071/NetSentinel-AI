
import requests

detection_data = {
    "schema_version": "1.0",
    "flow_id": "api-test-001",
    "timestamp": "2026-12-31T20:30:00+00:00",
    "source_ip": "192.168.1.10",
    "destination_ip": "192.168.1.20",
    "source_port": 54321,
    "destination_port": 80,
    "protocol": "TCP",
    "flow_duration": 2500000,
    "total_packets": 150,
    "total_bytes": 12500,
    "rf_prediction": "DDoS",
    "rf_confidence": 0.98,
    "anomaly_score": -0.15,
    "is_anomaly": True,
    "is_threat": True,
    "final_classification": "DDoS",
    "severity": "HIGH"
}

response = requests.post(
    "http://127.0.0.1:5000/api/detections",
    json=detection_data
)

print("Status Code:", response.status_code)
print("Response:", response.json())
