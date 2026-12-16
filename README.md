 # 🛡️ Project ANM

### Nhận Diện Và Giảm Tải Sự Cố DoS Trong Môi Trường Thí Nghiệm

*DoS Detection and Mitigation in an Experimental Environment*

<p align="center">

**NETWORK SECURITY · SYSTEM MONITORING · TRAFFIC ANALYSIS · MITIGATION**

</p>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

---

## 📖 Giới thiệu

**Project ANM** là dự án nghiên cứu và thực nghiệm về nhận diện, phân tích và giảm tải các sự cố từ chối dịch vụ (Denial of Service – DoS) trong môi trường mạng thí nghiệm độc lập.

Hệ thống tập trung nghiên cứu cơ chế cạn kiệt tài nguyên, theo dõi trạng thái hoạt động của Web Server và phân tích các dấu hiệu bất thường thông qua dữ liệu mạng và tài nguyên hệ thống.

Dự án hướng đến việc xây dựng một mô hình thực nghiệm có khả năng **giám sát, nhận diện dấu hiệu quá tải và áp dụng các giải pháp giảm tải**, đồng thời đánh giá hiệu quả dựa trên dữ liệu trước và sau khi triển khai.

> Phạm vi thực nghiệm được giới hạn trong môi trường Lab do nhóm quản lý, sử dụng các kịch bản kiểm thử tải hợp lệ và có kiểm soát.

---

## ✨ Tính năng nổi bật

### 🌐 Web Server & Infrastructure

- Xây dựng môi trường Web Server trên Ubuntu Linux.
- Sử dụng Nginx để tiếp nhận và xử lý các yêu cầu HTTP.
- Quản lý cấu hình máy chủ và các dịch vụ mạng.
- Theo dõi trạng thái hoạt động và khả năng đáp ứng của Server.

### 📊 System Monitoring

- Giám sát mức sử dụng CPU và RAM.
- Theo dõi số lượng kết nối TCP và Socket.
- Thu thập thông tin lưu lượng mạng.
- Đo thời gian phản hồi HTTP (Latency).
- Theo dõi trạng thái dịch vụ và Server Logs.

### 🔍 DoS Detection

- Phân tích sự thay đổi bất thường của tài nguyên hệ thống.
- Theo dõi số lượng yêu cầu HTTP trong các khoảng thời gian.
- Nhận diện các dấu hiệu quá tải thông qua nhiều chỉ số.
- Ghi nhận và phân tích dữ liệu phục vụ quá trình đánh giá.

### 🛡️ DoS Mitigation

- Triển khai cơ chế giới hạn tốc độ truy cập (Rate Limiting).
- Kiểm soát số lượng yêu cầu HTTP trong khoảng thời gian xác định.
- Hạn chế tình trạng quá tải tài nguyên máy chủ.
- Theo dõi phản hồi của hệ thống sau khi áp dụng giải pháp.

### 📈 Performance Evaluation

- Thực hiện kiểm thử tải bằng ApacheBench.
- Thu thập dữ liệu trước và sau khi áp dụng giải pháp.
- So sánh CPU, RAM, Socket và Latency.
- Phân tích tỷ lệ lỗi HTTP và khả năng đáp ứng của Server.
- Đánh giá ưu điểm, hạn chế và hiệu quả của từng giải pháp.

---

## 🏗️ System Architecture

Dự án được tổ chức thành các thành phần chức năng chính:

| Component | Description |
|---|---|
| Web Server | Tiếp nhận và xử lý yêu cầu HTTP |
| Monitoring | Thu thập thông số tài nguyên hệ thống |
| Detection | Phân tích và nhận diện dấu hiệu quá tải |
| Mitigation | Triển khai giải pháp giảm tải |
| Evaluation | Đánh giá hiệu quả qua dữ liệu thực nghiệm |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Ubuntu Linux | Operating System |
| Nginx | Web Server |
| Python | Monitoring & Development |
| ApacheBench | HTTP Load Benchmarking |
| Prometheus | Metrics Collection |
| Grafana | Monitoring & Visualization |
| Git & GitHub | Source Code Management |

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
├── docs/                   # Research & Documentation
│
├── src/                    # Main Source Code
│   ├── server/             # Web Server
│   ├── monitoring/         # System Monitoring
│   ├── detection/          # DoS Detection
│   ├── mitigation/         # DoS Mitigation
│   └── tests/              # Testing
│
├── config/                 # System Configuration
│   └── nginx/              # Nginx Configuration
│
├── scripts/                # Supporting Scripts
│
├── results/                # Experimental Results
│
├── images/                 # Diagrams & Screenshots
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 🔀 Development Workflow

Dự án sử dụng Git và GitHub để quản lý mã nguồn, phân chia nhiệm vụ và kiểm soát quá trình phát triển.

| Branch | Purpose |
|---|---|
| `main` | Phiên bản ổn định của dự án |
| `dev` | Nhánh phát triển và tích hợp |
| `feature/*` | Nhánh làm việc riêng của từng thành viên |

**Development Process:**

1. Thành viên tạo nhánh riêng từ `dev`.
2. Phát triển chức năng được phân công.
3. Commit và push mã nguồn lên GitHub.
4. Tạo Pull Request vào `dev`.
5. Trưởng nhóm kiểm tra và tích hợp.
6. Kiểm thử toàn bộ hệ thống.
7. Merge `dev` vào `main` khi phiên bản đạt yêu cầu.

---

## 🎯 Project Goals

- Nghiên cứu và hiểu rõ cơ chế hoạt động của DoS.
- Xây dựng môi trường mạng thí nghiệm thực tế.
- Phát triển khả năng giám sát và nhận diện quá tải.
- Triển khai các giải pháp giảm tải phù hợp.
- Đánh giá hiệu quả thông qua dữ liệu thực nghiệm.

---

<p align="center">

**PROJECT ANM**

*Research · Detect · Monitor · Mitigate*

**Network Security Laboratory Project**

</p>
