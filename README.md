# 🛡️ Project ANM

### Nhận Diện Và Giảm Tải Sự Cố DoS Trong Môi Trường Thí Nghiệm

*DoS Detection and Mitigation in an Experimental Environment*

<p align="center">

**NETWORK SECURITY · SYSTEM MONITORING · TRAFFIC ANALYSIS · MITIGATION**

</p>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

---

## 📖 Giới thiệu

**Project ANM** là dự án nghiên cứu và thực nghiệm về nhận diện, phân tích và giảm tải các sự cố từ chối dịch vụ (Denial of Service – DoS) trong môi trường mạng thí nghiệm độc lập.

Hệ thống tập trung nghiên cứu cơ chế cạn kiệt tài nguyên, theo dõi trạng thái hoạt động của Web Server và phân tích các dấu hiệu bất thường thông qua dữ liệu mạng và tài nguyên hệ thống.

Dự án hướng đến việc xây dựng một mô hình thực nghiệm có khả năng:

- Thu thập và giám sát thông số hoạt động của hệ thống.
- Phân tích dữ liệu nhằm nhận diện dấu hiệu bất thường và quá tải.
- Ghi nhận cảnh báo khi phát hiện các chỉ số vượt ngưỡng.
- Áp dụng cơ chế kiểm soát lưu lượng HTTP thông qua Nginx Rate Limiting.
- Đánh giá hiệu quả hệ thống bằng các kịch bản kiểm thử tải có kiểm soát.

> Phạm vi thực nghiệm được giới hạn trong môi trường Lab do nhóm quản lý, sử dụng các kịch bản kiểm thử tải hợp lệ và có kiểm soát.

---

## ✨ Tính năng nổi bật

### 🌐 Web Server & Infrastructure

- Xây dựng môi trường Web Server sử dụng Python Flask.
- Sử dụng Nginx làm Reverse Proxy tiếp nhận và chuyển tiếp các yêu cầu HTTP.
- Xây dựng REST API phục vụ tiếp nhận và truy xuất dữ liệu metrics.
- Quản lý cấu hình máy chủ và các dịch vụ liên quan.
- Cung cấp API kiểm tra trạng thái hoạt động của hệ thống.

### 📊 System Monitoring

- Thu thập thông tin sử dụng CPU và RAM.
- Theo dõi lưu lượng mạng đầu vào và đầu ra.
- Thu thập tốc độ yêu cầu HTTP (Request Rate).
- Gửi dữ liệu metrics về Flask Server thông qua REST API.
- Tích hợp Prometheus để thu thập và lưu trữ metrics giám sát.
- Sử dụng Grafana để trực quan hóa dữ liệu trên Dashboard.

### 🔍 DoS Detection

- Phân tích sự thay đổi bất thường của tài nguyên hệ thống.
- Theo dõi Request Rate và các chỉ số CPU, RAM, Network.
- Sử dụng ngưỡng cảnh báo để đánh giá trạng thái hoạt động.
- Nhận diện dấu hiệu nghi ngờ DoS dựa trên sự kết hợp của nhiều chỉ số.
- Tạo cảnh báo với các mức độ INFO, WARNING và CRITICAL.
- Lưu trữ lịch sử cảnh báo phục vụ quá trình theo dõi và đánh giá.

### 🛡️ DoS Mitigation

- Triển khai Nginx Rate Limiting để kiểm soát tốc độ truy cập HTTP.
- Giới hạn tốc độ yêu cầu theo địa chỉ IP.
- Kiểm soát số lượng kết nối đồng thời.
- Sử dụng HTTP 429 khi yêu cầu vượt quá giới hạn cấu hình.
- Đánh giá khả năng kiểm soát lưu lượng thông qua các bài kiểm thử tải.

**Implementation Note:** Nginx Rate Limiting là cơ chế kiểm soát lưu lượng đã được cấu hình và kiểm thử. Module Python Mitigation hiện chưa có logic xử lý hoàn chỉnh.

### 📈 Performance Evaluation

- Thực hiện kiểm thử tải bằng ApacheBench và các công cụ kiểm thử.
- Đánh giá thời gian phản hồi API.
- Kiểm tra khả năng xử lý nhiều yêu cầu đồng thời.
- Theo dõi tỷ lệ HTTP 200, HTTP 429 và các lỗi phát sinh.
- Đánh giá khả năng lưu trữ và truy xuất metrics.
- So sánh hiệu năng hệ thống trong các kịch bản kiểm thử khác nhau.

---

## 🏗️ System Architecture

Project ANM được tổ chức thành các thành phần chức năng phối hợp nhằm giám sát, phân tích và kiểm soát lưu lượng HTTP trong môi trường thí nghiệm.

| Component | Description |
|---|---|
| Web Server & API | Flask cung cấp REST API tiếp nhận và truy xuất dữ liệu |
| Monitoring | Thu thập CPU, RAM, Network Traffic và Request Rate |
| Detection | Phân tích metrics theo ngưỡng, nhận diện dấu hiệu bất thường và tạo Alert |
| Mitigation | Nginx Rate Limiting kiểm soát tốc độ và số lượng kết nối HTTP |
| Metrics Storage | SQLite lưu trữ metrics và lịch sử Alert |
| Monitoring Visualization | Prometheus thu thập metrics, Grafana hiển thị Dashboard |
| Performance Evaluation | Kiểm thử tải và đánh giá hiệu năng hệ thống |

### Data Flow

1. Monitoring thu thập các thông số hoạt động của hệ thống.
2. Metrics được gửi đến Flask Server thông qua REST API.
3. Server kiểm tra dữ liệu và lưu trữ metrics vào SQLite.
4. Detection phân tích metrics, đánh giá các chỉ số theo ngưỡng và tạo Alert khi phát hiện bất thường.
5. Các Alert được lưu trữ để phục vụ việc truy xuất và theo dõi.
6. Nginx Rate Limiting kiểm soát lưu lượng HTTP theo cấu hình triển khai.
7. Prometheus thu thập metrics từ Flask Server.
8. Grafana sử dụng dữ liệu Prometheus để hiển thị Dashboard giám sát.

> Lưu ý: Nginx Rate Limiting hoạt động theo cấu hình kiểm soát lưu lượng. Hệ thống hiện chưa triển khai cơ chế tự động kích hoạt Python Mitigation từ các cảnh báo Detection.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Operating System & Experimental Environment |
| Python 3.11+ | Application Development |
| Flask | Web Server & REST API |
| Nginx | Reverse Proxy & HTTP Rate Limiting |
| SQLite | Metrics & Alert Storage |
| Prometheus | Metrics Collection & Monitoring |
| Grafana | Monitoring Dashboard & Visualization |
| Docker | Container Deployment |
| ApacheBench | HTTP Load Benchmarking |
| pytest | Automated Testing |
| Git & GitHub | Source Code Management |

---

## ⚙️ System Configuration

| Component | Address | Purpose |
|---|---|---|
| Flask Server | `http://127.0.0.1:5000` | Backend API |
| Nginx | `http://127.0.0.1:8080` | Reverse Proxy & Rate Limiting |
| Prometheus | `http://localhost:9090` | Metrics Collection |
| Grafana | `http://localhost:3000` | Monitoring Dashboard |

### Important API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Kiểm tra trạng thái Flask Server |
| GET | `/api/health` | Kiểm tra trạng thái API |
| GET | `/api/system/status` | Truy xuất trạng thái hệ thống |
| POST | `/api/metrics` | Gửi metrics đến Server |
| GET | `/api/metrics/latest` | Lấy metrics mới nhất |
| GET | `/api/metrics` | Truy xuất danh sách metrics |
| GET | `/api/alerts` | Truy xuất lịch sử cảnh báo |
| GET | `/metrics` | Cung cấp metrics cho Prometheus |

---

## 👥 Team Members

| Member | Responsibility |
|---|---|
| **Quang Vũ** | Server & Infrastructure |
| **Thúy Vy** | System Monitoring |
| **Đức Hòa** | DoS Detection & Mitigation |

---

## 📁 Repository Structure

```text
Project-ANM/
│
├── config/
│   ├── grafana/
│   │   ├── dashboards/
│   │   │   └── project_anm_dashboard.json
│   │   └── provisioning/
│   │       ├── dashboards/
│   │       │   └── dashboard.yml
│   │       └── datasources/
│   │           └── datasource.yml
│   │
│   ├── nginx/
│   │   ├── nginx.conf
│   │   └── rate_limit.conf
│   │
│   ├── prometheus/
│   │   └── prometheus.yml
│   │
│   └── settings.py
│
├── docs/
│   ├── api_specification.md
│   ├── architecture.md
│   ├── detection_rules.md
│   ├── installation.md
│   ├── module_contracts.md
│   └── team_workflow.md
│
├── images/
│
├── results/
│
├── scripts/
│   ├── start_server.py
│   └── test_environment.py
│
├── src/
│   ├── common/
│   │   ├── alert_schema.py
│   │   ├── constants.py
│   │   └── metrics_schema.py
│   │
│   ├── detection/
│   │   ├── analyzer.py
│   │   ├── detector.py
│   │   └── rules.py
│   │
│   ├── mitigation/
│   │   ├── limiter.py
│   │   ├── manager.py
│   │   └── policies.py
│   │
│   ├── monitoring/
│   │   ├── collector.py
│   │   ├── metrics.py
│   │   └── service.py
│   │
│   ├── server/
│   │   ├── alert_store.py
│   │   ├── app.py
│   │   ├── metrics_store.py
│   │   └── routes.py
│   │
│   └── tests/
│       ├── test_common.py
│       ├── test_detection.py
│       ├── test_mitigation.py
│       ├── test_monitoring.py
│       └── test_server.py
│
├── tests/
│   └── performance/
│       ├── test_api_response.py
│       ├── test_concurrent_requests.py
│       ├── test_flask_stability_safe.py
│       └── test_metrics_storage.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧪 Testing

Project ANM sử dụng pytest để kiểm thử các module chức năng và các script riêng để đánh giá hiệu năng.

### 1. Environment Verification

```powershell
python scripts/test_environment.py
```

### 2. Module Testing

Chạy toàn bộ kiểm thử module:

```powershell
python -m pytest src/tests -v
```

Chạy kiểm thử từng module:

```powershell
python -m pytest src/tests/test_server.py -v
python -m pytest src/tests/test_common.py -v
python -m pytest src/tests/test_monitoring.py -v
python -m pytest src/tests/test_detection.py -v
python -m pytest src/tests/test_mitigation.py -v
```

### 3. Performance Testing

Các bài kiểm thử hiệu năng được đặt trong `tests/performance/`.

```powershell
python -m pytest tests/performance/test_api_response.py -v
python -m pytest tests/performance/test_concurrent_requests.py -v
python -m pytest tests/performance/test_flask_stability_safe.py -v
python -m pytest tests/performance/test_metrics_storage.py -v
```

> Chỉ chạy các bài kiểm thử hiệu năng sau khi đã kiểm tra cấu hình và điều kiện thực thi. Sử dụng phiên bản `test_flask_stability_safe.py` để tránh tác động đến database thực tế.

---

## 🔀 Development Workflow

Dự án sử dụng Git và GitHub để quản lý mã nguồn, phân chia nhiệm vụ và kiểm soát quá trình phát triển.

| Branch | Purpose |
|---|---|
| `main` | Phiên bản ổn định của dự án |
| `dev` | Nhánh phát triển và tích hợp |
| `quangvu` | Server & Infrastructure |
| `thuyvy` | System Monitoring |
| `duchoa` | DoS Detection & Mitigation |

### Development Process

1. Thành viên làm việc trên nhánh được phân công.
2. Phát triển chức năng theo nhiệm vụ và module contracts.
3. Kiểm thử chức năng trước khi tích hợp.
4. Commit và push mã nguồn lên GitHub.
5. Tạo Pull Request vào nhánh `dev`.
6. Trưởng nhóm kiểm tra và tích hợp các module.
7. Thực hiện kiểm thử tích hợp toàn hệ thống.
8. Merge `dev` vào `main` khi phiên bản đạt yêu cầu.

---

## 🎯 Project Goals

- Nghiên cứu và hiểu rõ cơ chế hoạt động của DoS.
- Xây dựng môi trường mạng thí nghiệm có kiểm soát.
- Phát triển hệ thống giám sát tài nguyên và lưu lượng mạng.
- Phân tích dữ liệu nhằm nhận diện dấu hiệu bất thường.
- Triển khai cơ chế kiểm soát lưu lượng HTTP.
- Đánh giá hiệu quả thông qua dữ liệu thực nghiệm.
- Nâng cao kiến thức về Network Security, System Monitoring và Infrastructure.

---

## ⚠️ Scope & Limitations

- Hệ thống được xây dựng phục vụ mục đích nghiên cứu và học tập trong môi trường Lab.
- Các bài kiểm thử tải chỉ thực hiện trên máy chủ và hệ thống thuộc phạm vi quản lý của nhóm.
- Detection dựa trên các ngưỡng và chỉ số được cấu hình, không đảm bảo nhận diện mọi dạng DoS.
- Nginx Rate Limiting là cơ chế kiểm soát lưu lượng đang được sử dụng trong triển khai.
- Module Python Mitigation chưa hoàn thiện logic tự động xử lý.
- Kết quả thực nghiệm phụ thuộc vào cấu hình phần cứng, môi trường mạng và điều kiện kiểm thử.

---

<p align="center">

**PROJECT ANM**

*Research · Detect · Monitor · Mitigate*

**Network Security Laboratory Project**

</p>