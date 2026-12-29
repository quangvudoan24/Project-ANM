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

---

## 11. Kiến trúc tích hợp cuối cùng (Tuần 5)

Phần này mô tả kiến trúc và trạng thái tích hợp thực tế của Project ANM sau giai đoạn kiểm thử và tích hợp cuối cùng.

### 11.1. Sơ đồ kiến trúc hệ thống sau tích hợp
```text
Monitoring Module
    |
    | POST /api/metrics
    v
Flask Server
    |-- Kiểm tra dữ liệu Metrics
    |-- Lưu Metrics vào SQLite Metrics Store
    |-- Gọi detect_dos()
    |       |
    |       v
    |   Detection Module
    |       |
    |       | Tạo Alert
    |       v
    |   SQLite Alert Store
    |
    | GET /metrics
    v
Prometheus
    |
    v
Grafana Dashboard

Client
    |
    v
Nginx Reverse Proxy
    |
    | Rate Limiting
    v
Flask Server
```

### 11.2. Luồng xử lý dữ liệu

1. Monitoring thu thập các thông số CPU, RAM, Network và Request Rate.
2. Monitoring gửi dữ liệu đến Flask thông qua API POST /api/metrics.
3. Flask kiểm tra tính hợp lệ của dữ liệu thông qua Common Schema.
4. Dữ liệu Metrics được lưu vào SQLite Metrics Store.
5. Flask gọi hàm detect_dos() để chuyển dữ liệu đến Detection Module.
6. Detection phân tích dữ liệu và tạo các cảnh báo tương ứng.
7. Flask tiếp nhận và lưu Alert vào SQLite Alert Store.
8. Prometheus thu thập các chỉ số từ endpoint /metrics.
9. Grafana truy vấn Prometheus và hiển thị dữ liệu trên Dashboard.

### 11.3. Cơ chế phát hiện DoS

Detection Module sử dụng phương pháp phát hiện dựa trên ngưỡng (Rule-based Detection).

| Chỉ số | INFO | WARNING | CRITICAL |
|---|---:|---:|---:|
| Request Rate (req/s) | 60 | 100 | 150 |
| CPU Usage (%) | 50 | 70 | 85 |
| RAM Usage (%) | 60 | 75 | 90 |
| Network In (B/s) | 2.000.000 | 5.000.000 | 10.000.000 |
| Network Out (B/s) | 2.000.000 | 5.000.000 | 10.000.000 |

Điều kiện nghi ngờ DoS:

- Request Rate đạt mức CRITICAL và có ít nhất một chỉ số tài nguyên đạt WARNING hoặc CRITICAL.
- Hoặc có ít nhất hai chỉ số được phân tích đạt mức CRITICAL.

Khi phát hiện dấu hiệu DoS, hệ thống tạo cảnh báo tổng hợp DOS_ATTACK_SUSPECTED với mức độ CRITICAL.

### 11.4. Cơ chế bảo vệ Nginx

Nginx được cấu hình làm Reverse Proxy và áp dụng Rate Limiting để hạn chế lượng yêu cầu từ cùng một địa chỉ IP.

Các thông số cấu hình:

- Giới hạn tốc độ: 10 request/giây/IP.
- Burst: 20 request.
- Giới hạn kết nối đồng thời: 20 kết nối/IP.
- Khi vượt giới hạn, Nginx trả về HTTP 429.
- Cổng truy cập từ máy host: 8080.
- Flask backend: host.docker.internal:5000.

Lưu ý: Rate Limiting của Nginx hiện hoạt động theo cấu hình độc lập. Chưa xác nhận có cơ chế tự động nhận cảnh báo từ Detection để thay đổi chính sách Nginx.

### 11.5. Tích hợp Prometheus và Grafana

Prometheus thu thập dữ liệu từ Flask thông qua endpoint /metrics, với chu kỳ 5 giây.

Grafana sử dụng datasource Project-ANM-Prometheus để hiển thị các thông số:

1. CPU Usage.
2. RAM Usage.
3. Network Incoming.
4. Network Outgoing.
5. Request Rate.

Các biểu đồ sử dụng dữ liệu được Prometheus thu thập từ endpoint của Flask.

### 11.6. Trạng thái triển khai các module

| Thành phần | Trạng thái |
|---|---|
| Flask Server | Đã triển khai và kiểm thử |
| Common Schema | Đã tích hợp |
| SQLite Metrics Store | Đã triển khai |
| SQLite Alert Store | Đã triển khai |
| Monitoring | Đã tích hợp luồng nhận Metrics |
| Detection | Đã tích hợp vào Flask |
| Nginx Rate Limiting | Đã cấu hình và kiểm thử |
| Prometheus | Đã kết nối và thu thập Metrics |
| Grafana | Đã cấu hình Dashboard |
| Python Mitigation Module | Chưa có logic triển khai |
| Tự động kích hoạt Mitigation từ Detection | Chưa triển khai/xác nhận |

### 11.7. Kết quả kiểm tra tích hợp

Các kết quả kiểm tra đã thực hiện:

- Flask Health API trả về HTTP 200.
- Nginx Health Check trả về HTTP 200.
- Nginx chuyển tiếp yêu cầu đến Flask thành công.
- Cấu hình Nginx vượt qua kiểm tra cú pháp nginx -t.
- Prometheus xác nhận target Flask ở trạng thái UP.
- Các chỉ số CPU, RAM, Network và Request Rate đã xuất hiện trên Prometheus.
- Grafana hiển thị dữ liệu trên 5 biểu đồ giám sát.
- Các bài kiểm thử hiệu năng và ổn định trong Tuần 4 đã hoàn thành theo kết quả ghi nhận.

### 11.8. Hạn chế và hướng phát triển

- Python Mitigation Module hiện chưa có logic xử lý hoàn chỉnh.
- Chưa có cơ chế tự động điều khiển chính sách Nginx dựa trên cảnh báo Detection.
- Cần tiếp tục kiểm thử luồng Detection và Mitigation ở mức tích hợp nếu nhóm bổ sung triển khai Mitigation.
- Dữ liệu dùng trong kiểm thử cần được phân biệt với dữ liệu giám sát trực tiếp từ hệ thống thực tế.

Những nội dung trên phản ánh đúng phạm vi triển khai và kết quả kiểm thử hiện tại của Project ANM.
