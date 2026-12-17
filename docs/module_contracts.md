# Module Contracts – Project ANM

## 1. Mục đích

Tài liệu quy định chức năng, dữ liệu đầu vào, dữ liệu đầu ra và nguyên tắc giao tiếp giữa các module trong Project ANM.

Mọi thành viên phải tuân thủ tài liệu này khi phát triển source code.

## 2. Phân công module

| Module         | Người phụ trách | Trách nhiệm                                   |
| -------------- | --------------- | --------------------------------------------- |
| Server         | Quang Vũ        | Flask, REST API, Dashboard, tích hợp hệ thống |
| Common         | Quang Vũ        | Schema, constants và định dạng dữ liệu chung  |
| Monitoring     | Thúy Vy         | Thu thập và cung cấp metrics                  |
| Detection      | Đức Hòa         | Phân tích metrics và phát hiện dấu hiệu DoS   |
| Mitigation     | Đức Hòa         | Áp dụng chính sách giảm thiểu tải             |
| Infrastructure | Quang Vũ        | Nginx, Prometheus, cấu hình triển khai        |
| Tests          | Cả nhóm         | Kiểm thử từng module                          |

## 3. Kiến trúc giao tiếp

Luồng xử lý chính:

1. Client gửi HTTP request đến Nginx.
2. Nginx chuyển tiếp request đến Flask Server.
3. Monitoring thu thập dữ liệu hệ thống và lưu lượng mạng.
4. Prometheus thu thập và lưu trữ metrics.
5. Detection phân tích dữ liệu để phát hiện dấu hiệu bất thường.
6. Mitigation tiếp nhận kết quả phát hiện và áp dụng chính sách giảm thiểu.
7. Server cung cấp API để hiển thị trạng thái hệ thống.
8. Grafana trực quan hóa dữ liệu giám sát từ Prometheus.

## 4. Quy định dữ liệu chung

### 4.1. Metrics

File quản lý: `src/common/metrics_schema.py`

Dữ liệu metrics thống nhất:

    {
        "timestamp": "2026-12-17T08:00:00Z",
        "cpu_usage": 45.5,
        "ram_usage": 60.2,
        "network_in": 1200,
        "network_out": 850,
        "request_rate": 150
    }

Quy định:

- timestamp sử dụng định dạng ISO 8601.
- cpu_usage và ram_usage tính theo phần trăm.
- network_in và network_out tính theo byte/giây.
- request_rate tính theo requests/second.
- Các giá trị phải là dữ liệu đo thực tế, không tự tạo số liệu giả để thay thế.

### 4.2. Alert

File quản lý: `src/common/alert_schema.py`

Cấu trúc cảnh báo:

    {
        "alert_id": "ALERT-001",
        "timestamp": "2026-12-17T08:00:00Z",
        "severity": "WARNING",
        "type": "HIGH_REQUEST_RATE",
        "message": "Request rate exceeds configured threshold",
        "source": "detection"
    }

Các mức độ:

- INFO: Thông tin.
- WARNING: Có dấu hiệu bất thường.
- CRITICAL: Tình trạng nghiêm trọng.

### 4.3. Constants

File quản lý: `src/common/constants.py`

Quy định các giá trị dùng chung:

- Tên trạng thái hệ thống.
- Mức độ cảnh báo.
- Tên loại metrics.
- Các giá trị mặc định được thống nhất.

Không tự khai báo lại những hằng số đã tồn tại trong common.

## 5. Quy định chức năng từng module

### 5.1. Server – Quang Vũ

Thư mục: `src/server/`

Chịu trách nhiệm:

- Khởi chạy Flask.
- Cung cấp REST API.
- Tiếp nhận và hiển thị dữ liệu từ các module.
- Tích hợp Dashboard.

### 5.2. Monitoring – Thúy Vy

Thư mục: `src/monitoring/`

Chịu trách nhiệm:

- Thu thập CPU, RAM.
- Theo dõi lưu lượng mạng.
- Theo dõi số lượng kết nối và request rate.
- Cung cấp metrics theo schema chung.
- Tích hợp dữ liệu với Prometheus.

### 5.3. Detection – Đức Hòa

Thư mục: `src/detection/`

Chịu trách nhiệm:

- Phân tích metrics.
- Xây dựng quy tắc phát hiện bất thường.
- Nhận diện dấu hiệu DoS.
- Tạo kết quả phát hiện và cảnh báo theo schema chung.

### 5.4. Mitigation – Đức Hòa

Thư mục: `src/mitigation/`

Chịu trách nhiệm:

- Tiếp nhận kết quả Detection.
- Quản lý chính sách giảm thiểu.
- Áp dụng rate limiting và các biện pháp phù hợp.
- Ghi nhận kết quả trước và sau giảm thiểu.

Mọi hoạt động thử nghiệm chỉ được thực hiện trong môi trường Lab được nhóm quản lý.

## 6. Nguyên tắc tích hợp

- Không tự ý thay đổi schema chung.
- Không đổi tên file hoặc hàm giao tiếp đã thống nhất mà chưa trao đổi.
- Không import trực tiếp các thành phần nội bộ không được công khai của module khác.
- Các module phải có giao diện đầu vào và đầu ra rõ ràng.
- Mỗi module phải có kiểm thử riêng.
- Thay đổi ảnh hưởng đến nhiều module phải được thống nhất trước khi thực hiện.

## 7. Quy trình thay đổi hợp đồng dữ liệu

Nếu cần thay đổi schema hoặc giao diện giao tiếp:

1. Thành viên đề xuất thay đổi.
2. Trao đổi với người quản lý module liên quan.
3. Quang Vũ cập nhật tài liệu chung.
4. Các thành viên cập nhật code tương ứng.
5. Kiểm thử tích hợp trước khi merge vào dev.
