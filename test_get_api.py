
import requests

response = requests.get(
    "http://127.0.0.1:5000/api/detections"
)

print("Status Code:", response.status_code)

data = response.json()

print("Total Detections:", data["total"])

print("\nDetection Records:")

for detection in data["detections"]:
    print("-----------------------------")
    print("Flow ID:", detection["flow_id"])
    print("Source IP:", detection["source_ip"])
    print("Destination IP:", detection["destination_ip"])
    print("Classification:", detection["final_classification"])
    print("Severity:", detection["severity"])
