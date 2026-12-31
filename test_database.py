
from datetime import datetime, timezone

from database.models import save_detection, get_all_detections


test_data = {
    "schema_version": "1.0",
    "flow_id": "test-flow-002",
    "timestamp": datetime.now(timezone.utc),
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


try:
    save_detection(test_data)
    print("Detection saved successfully!")

    detections = get_all_detections()

    print("\nStored detections:")
    for detection in detections:
        print(detection)

except Exception as e:
    print("Database test failed:", e)
