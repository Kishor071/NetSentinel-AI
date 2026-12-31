
from database.connection import get_db_connection


def save_detection(data):

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO detections (
            flow_id,
            schema_version,
            timestamp,
            source_ip,
            destination_ip,
            source_port,
            destination_port,
            protocol,
            flow_duration,
            total_packets,
            total_bytes,
            rf_prediction,
            rf_confidence,
            anomaly_score,
            is_anomaly,
            is_threat,
            final_classification,
            severity
        )
        VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s
        )
    """

    values = (
        data["flow_id"],
        data["schema_version"],
        data["timestamp"],
        data["source_ip"],
        data["destination_ip"],
        data["source_port"],
        data["destination_port"],
        data["protocol"],
        data["flow_duration"],
        data["total_packets"],
        data["total_bytes"],
        data["rf_prediction"],
        data["rf_confidence"],
        data["anomaly_score"],
        data["is_anomaly"],
        data["is_threat"],
        data["final_classification"],
        data["severity"]
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


def get_all_detections():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = "SELECT * FROM detections ORDER BY timestamp DESC"

    cursor.execute(query)

    detections = cursor.fetchall()

    cursor.close()
    connection.close()

    return detections


def get_dashboard_stats():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            COUNT(*) AS total_detections,
            SUM(is_threat = 1) AS total_threats,
            SUM(is_anomaly = 1) AS total_anomalies,
            SUM(severity = 'HIGH') AS high_severity
        FROM detections
    """

    cursor.execute(query)
    stats = cursor.fetchone()

    cursor.close()
    connection.close()

    return stats


def get_recent_detections(limit=10):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT *
        FROM detections
        ORDER BY timestamp DESC
        LIMIT %s
    """

    cursor.execute(query, (limit,))
    detections = cursor.fetchall()

    cursor.close()
    connection.close()

    return detections