# Project ANM - API Specification

## 1. Overview

This document describes the REST API provided by the Project ANM Flask Server.

- Application: Project ANM
- API version: 1.0.0
- Backend: Python Flask
- Data format: JSON
- Default server port: 5000
- API prefix: `/api`

## 2. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check Flask server health |
| GET | `/api/health` | Check API availability |
| GET | `/api/system/status` | Get application status |
| POST | `/api/metrics` | Receive and store metrics |
| GET | `/api/metrics/latest` | Retrieve latest metrics |
| GET | `/api/metrics` | Retrieve metrics history |
| GET | `/metrics` | Expose metrics for Prometheus |

## 3. Health Check

### GET /health

Checks whether the Flask application is running.

Successful response: HTTP 200

```json
{
  "status": "healthy",
  "application": "Project ANM",
  "version": "1.0.0"
}
```

### GET /api/health

Checks API availability.

Successful response: HTTP 200

```json
{
  "status": "healthy",
  "service": "Project ANM API"
}
```

### GET /api/system/status

Returns basic application status.

Successful response: HTTP 200

```json
{
  "application": "Project ANM",
  "status": "running",
  "api_version": "1.0.0"
}
```

## 4. Metrics API

### 4.1. Submit Metrics

**Method:** POST

**Endpoint:** `/api/metrics`

**Content-Type:** `application/json`

Receives metrics data from the Monitoring module and stores valid records in SQLite.

Request body:

```json
{
  "timestamp": "2026-12-18T08:00:00Z",
  "cpu_usage": 45.5,
  "ram_usage": 60.2,
  "network_in": 1200,
  "network_out": 850,
  "request_rate": 150
}
```

Required fields:

| Field | Type | Description |
|---|---|---|
| timestamp | String | ISO 8601 timestamp with timezone |
| cpu_usage | Number | CPU usage percentage (0-100) |
| ram_usage | Number | RAM usage percentage (0-100) |
| network_in | Number | Incoming traffic (bytes/second) |
| network_out | Number | Outgoing traffic (bytes/second) |
| request_rate | Number | Requests per second |

Successful response: HTTP 201

```json
{
  "status": "success",
  "message": "Metrics received successfully",
  "record_id": 1
}
```

Possible error responses:

| HTTP Status | Description |
|---|---|
| 400 | Invalid or missing metrics data |
| 415 | Content-Type is not application/json |
| 500 | Failed to store metrics |

### 4.2. Retrieve Latest Metrics

**Method:** GET

**Endpoint:** `/api/metrics/latest`

Returns the latest stored metrics record.

Successful response: HTTP 200

```json
{
  "status": "success",
  "data": {
    "timestamp": "2026-12-18T08:00:00Z",
    "cpu_usage": 45.5,
    "ram_usage": 60.2,
    "network_in": 1200,
    "network_out": 850,
    "request_rate": 150
  }
}
```

Possible error responses:

| HTTP Status | Description |
|---|---|
| 404 | No metrics available |
| 500 | Failed to retrieve metrics |

### 4.3. Retrieve Metrics History

**Method:** GET

**Endpoint:** `/api/metrics`

Optional query parameter:

| Parameter | Type | Default | Constraint |
|---|---|---|---|
| limit | Integer | 100 | 1 to 1000 |

Example:

`GET /api/metrics?limit=10`

Successful response: HTTP 200

```json
{
  "status": "success",
  "count": 1,
  "data": [
    {
      "timestamp": "2026-12-18T08:00:00Z",
      "cpu_usage": 45.5,
      "ram_usage": 60.2,
      "network_in": 1200,
      "network_out": 850,
      "request_rate": 150
    }
  ]
}
```

Possible error responses:

| HTTP Status | Description |
|---|---|
| 400 | Invalid limit or limit outside the allowed range |
| 500 | Failed to retrieve metrics |

## 5. Prometheus Metrics Endpoint

### GET /metrics

Exposes the latest stored metrics in Prometheus exposition format.

Prometheus scrapes this endpoint to collect application metrics.

Available metric names:

| Metric | Description |
|---|---|
| anm_metrics_available | Indicates whether metrics data is available |
| anm_cpu_usage_percent | CPU usage percentage |
| anm_ram_usage_percent | RAM usage percentage |
| anm_network_in_bytes_per_second | Incoming network traffic |
| anm_network_out_bytes_per_second | Outgoing network traffic |
| anm_request_rate_per_second | HTTP request rate |

## 6. Data Validation

Metrics submitted to the server must satisfy the shared schema in:

`src/common/metrics_schema.py`

Validation rules:

- All required fields must be present.
- Timestamp must use ISO 8601 and include timezone information.
- Numeric fields must contain non-negative numbers.
- Boolean values are not accepted as numeric measurements.
- CPU and RAM usage must be between 0 and 100.
- Invalid data must not be stored.

## 7. Storage

Metrics records are stored in SQLite.

Database location:

`data/metrics.db`

The server provides:

- Latest metrics retrieval.
- Historical metrics retrieval.
- Persistent storage across application restarts.

## 8. Integration Notes

- Monitoring submits metrics through `POST /api/metrics`.
- Server validates incoming data using the shared Common schema.
- Server stores valid metrics in SQLite.
- Prometheus collects exported metrics through `GET /metrics`.
- Grafana queries Prometheus for visualization.

The API contract does not define the internal implementation of Monitoring, Detection, or Mitigation modules.
