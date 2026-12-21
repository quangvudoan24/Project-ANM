# Project ANM - System Architecture

## 1. Introduction

Project ANM is a laboratory project for monitoring system metrics and studying Denial of Service (DoS) detection and mitigation.

The system is designed with separate modules to support independent development and integration.

## 2. System Architecture Overview

The architecture consists of the following main components:

1. Client
2. Nginx Reverse Proxy
3. Flask Server
4. Common Data Schema
5. SQLite Metrics Storage
6. Monitoring Module
7. Prometheus
8. Detection Module
9. Mitigation Module
10. Grafana Dashboard

## 3. High-Level Architecture

```text
                    +------------------+
                    |      Client      |
                    +--------+---------+
                             |
                             | HTTP Request
                             v
                    +------------------+
                    |       Nginx      |
                    | Reverse Proxy    |
                    +--------+---------+
                             |
                             | Forward Request
                             v
                    +------------------+
                    |   Flask Server   |
                    |   REST API       |
                    +--------+---------+
                             |
                 +-----------+-----------+
                 |                       |
                 v                       v
        +----------------+      +----------------+
        |  Common Schema |      |  SQLite Store  |
        | Data Validation|      |  metrics.db    |
        +----------------+      +----------------+
                                         |
                                         v
                                +----------------+
                                |   Prometheus   |
                                | Metrics Scrape |
                                +--------+-------+
                                         |
                                         v
                                +----------------+
                                |    Grafana     |
                                |   Dashboard    |
                                +----------------+

       +------------------+
       | Monitoring Module|
       | System Metrics   |
       +--------+---------+
                |
                | POST /api/metrics
                v
       +------------------+
       |   Flask Server   |
       +------------------+

       +------------------+       +------------------+
       | Detection Module | ----> | Mitigation Module|
       +------------------+       +------------------+
```

The diagram represents the intended system architecture. The Monitoring, Detection, and Mitigation modules are developed separately and must be integrated through agreed interfaces.

## 4. Component Responsibilities

### 4.1. Nginx

Configuration:

`config/nginx/nginx.conf`

Responsibilities:

- Acts as the HTTP reverse proxy.
- Receives client requests on port 8080.
- Forwards requests to the Flask backend.
- Passes client and forwarding headers.
- Provides `/nginx-health` for health checking.

Backend address:

`host.docker.internal:5000`

### 4.2. Flask Server

Source directory:

`src/server/`

Responsibilities:

- Provides REST API endpoints.
- Receives metrics from Monitoring.
- Validates incoming metrics.
- Stores valid metrics in SQLite.
- Exposes the latest metrics to Prometheus.

Main endpoints:

- `/health`
- `/api/health`
- `/api/system/status`
- `/api/metrics`
- `/api/metrics/latest`
- `/metrics`

Startup script:

`scripts/start_server.py`

### 4.3. Common Module

Source directory:

`src/common/`

Main files:

- `constants.py`
- `metrics_schema.py`
- `alert_schema.py`

Responsibilities:

- Defines shared constants.
- Defines the common Metrics data format.
- Defines the common Alert data format.
- Validates shared data structures.

All modules should follow the agreed shared schemas.

### 4.4. SQLite Storage

Source file:

`src/server/metrics_store.py`

Database:

`data/metrics.db`

Responsibilities:

- Stores metrics records persistently.
- Retrieves the latest metrics record.
- Retrieves historical metrics.
- Uses parameterized SQL queries.

### 4.5. Monitoring Module

Source directory:

`src/monitoring/`

Assigned responsibility: Monitoring team member.

Expected responsibilities:

- Collect CPU and RAM usage.
- Collect network traffic.
- Calculate request rate.
- Provide metrics following the Common schema.
- Submit metrics to the Flask Server through the agreed API.

The internal implementation belongs to the Monitoring module owner.

### 4.6. Prometheus

Configuration:

`config/prometheus/prometheus.yml`

Responsibilities:

- Scrapes the Flask `/metrics` endpoint.
- Collects exported application metrics.
- Stores time-series monitoring data.

Scrape interval: 5 seconds.

Flask target:

`host.docker.internal:5000`

### 4.7. Grafana

Configuration directory:

`config/grafana/`

Dashboard:

`config/grafana/dashboards/project_anm_dashboard.json`

Responsibilities:

- Connects to Prometheus as a data source.
- Visualizes CPU and RAM usage.
- Visualizes incoming and outgoing network traffic.
- Visualizes request rate.

### 4.8. Detection Module

Source directory:

`src/detection/`

Assigned responsibility: Detection team member.

Expected responsibilities:

- Analyzes metrics.
- Identifies abnormal traffic patterns.
- Detects potential DoS behavior.
- Produces alerts following the shared Alert schema.

### 4.9. Mitigation Module

Source directory:

`src/mitigation/`

Assigned responsibility: Mitigation team member.

Expected responsibilities:

- Receives detection results.
- Manages mitigation policies.
- Applies agreed traffic control mechanisms.
- Records mitigation results.

All mitigation experiments must be performed only in the authorized laboratory environment.

## 5. Data Flow

### 5.1. Metrics Collection and Storage

1. Monitoring collects system metrics.
2. Monitoring formats data according to the Common Metrics schema.
3. Monitoring submits data to `POST /api/metrics`.
4. Flask validates the submitted data.
5. Valid data is stored in SQLite.
6. Invalid data is rejected with an appropriate HTTP status.

### 5.2. Prometheus Monitoring

1. Prometheus periodically requests Flask `/metrics`.
2. Flask reads the latest stored metrics.
3. Flask exports metrics in Prometheus exposition format.
4. Prometheus stores the collected time-series data.
5. Grafana queries Prometheus.
6. Grafana displays monitoring information.

### 5.3. Detection and Mitigation

The intended processing flow is:

1. Detection receives metrics through the agreed integration interface.
2. Detection analyzes metrics and identifies abnormal behavior.
3. Detection produces alerts using the shared Alert schema.
4. Mitigation consumes detection results through an agreed interface.
5. Mitigation applies policies in the authorized laboratory environment.

The internal interfaces and implementation details are maintained by the responsible module owners.

## 6. Shared Data Standards

### Metrics Schema

Defined in:

`src/common/metrics_schema.py`

Required fields:

- `timestamp`
- `cpu_usage`
- `ram_usage`
- `network_in`
- `network_out`
- `request_rate`

### Alert Schema

Defined in:

`src/common/alert_schema.py`

Required fields:

- `alert_id`
- `timestamp`
- `severity`
- `type`
- `message`
- `source`

Allowed severity levels:

- INFO
- WARNING
- CRITICAL

## 7. Infrastructure and Deployment

Project infrastructure includes:

| Component | Technology | Port |
|---|---|---|
| Flask Server | Python Flask | 5000 |
| Nginx | Docker | 8080 |
| Prometheus | Docker | 9090 |
| Grafana | Docker | 3000 |
| SQLite | SQLite | Local database file |

Prometheus is deployed using the project's Docker Compose configuration.

Nginx and Grafana are deployed as separate Docker containers.

## 8. Project Directory Structure

```text
Project-ANM/
├── config/
│   ├── grafana/
│   │   ├── dashboards/
│   │   └── provisioning/
│   ├── nginx/
│   └── prometheus/
├── data/
├── docs/
├── scripts/
│   ├── start_server.py
│   └── test_environment.py
├── src/
│   ├── common/
│   ├── detection/
│   ├── mitigation/
│   ├── monitoring/
│   ├── server/
│   └── tests/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 9. Development Principles

- Each member is responsible for their assigned module.
- Shared schemas must be agreed upon by the team.
- Modules communicate through documented interfaces.
- Internal implementation details must not be modified by other module owners without agreement.
- Each module should have independent tests.
- Integration tests should be performed after interfaces are agreed upon.
- DoS and mitigation experiments must remain within the authorized laboratory environment.

## 10. Current Implementation Status

The following infrastructure and server components have been implemented and tested:

- Flask REST API.
- Metrics validation through Common schema.
- SQLite metrics storage.
- Prometheus metrics endpoint.
- Nginx reverse proxy.
- Prometheus deployment and scraping.
- Grafana data source and dashboard.
- Server and Common automated tests.

Monitoring, Detection, and Mitigation integration must be verified separately with their respective module owners.

Metrics currently used for infrastructure verification may include test data and should not be interpreted as live hardware measurements unless supplied by the actual Monitoring module.
