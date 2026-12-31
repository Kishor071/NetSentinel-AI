
CREATE DATABASE IF NOT EXISTS netsentinel_ai;

USE netsentinel_ai;

CREATE TABLE IF NOT EXISTS detections (

    flow_id VARCHAR(36) PRIMARY KEY,
    schema_version VARCHAR(10) NOT NULL,

    timestamp DATETIME(6) NOT NULL,

    source_ip VARCHAR(45) NOT NULL,
    destination_ip VARCHAR(45) NOT NULL,

    source_port INT UNSIGNED,
    destination_port INT UNSIGNED,

    protocol VARCHAR(10),

    flow_duration BIGINT UNSIGNED,
    total_packets BIGINT UNSIGNED,
    total_bytes BIGINT UNSIGNED,

    rf_prediction VARCHAR(100),
    rf_confidence DECIMAL(6,5),

    anomaly_score DOUBLE,

    is_anomaly BOOLEAN NOT NULL,
    is_threat BOOLEAN NOT NULL,

    final_classification VARCHAR(100),
    severity VARCHAR(10),

    INDEX idx_timestamp (timestamp),
    INDEX idx_threat (is_threat),
    INDEX idx_severity (severity)

);
