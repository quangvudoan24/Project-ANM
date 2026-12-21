# DoS Detection Rules & Initial Mitigation Design – Project ANM

**Người phụ trách:** Đức Hòa (Detection & Mitigation)

## 1. Dấu hiệu bất thường của sự cố DoS
Khi Web Server (Nginx + Flask) chịu tấn công từ chối dịch vụ (HTTP Flood hoặc cạn kiệt kết nối), hệ thống sẽ xuất hiện các dấu hiệu bất thường đồng thời ở lưu lượng mạng và tài nguyên máy chủ:
- **Lưu lượng HTTP (`request_rate`) tăng đột biến:** Số lượng yêu cầu mỗi giây vượt xa mức truy cập thông thường.
- **Tài nguyên tính toán (`cpu_usage`, `ram_usage`) bão hòa:** CPU tăng vọt do phải xử lý liên tục các request mới; RAM tăng cao do mở nhiều kết nối/tiến trình đồng thời.
- **Băng thông mạng (`network_in`, `network_out`) tăng bất thường:** Lưu lượng gói tin đi vào máy chủ tăng đột ngột.

## 2. Quy tắc phát hiện DoS ban đầu (`src/detection/rules.py`)

| Chỉ số (Metric) | Đơn vị | Ngưỡng Warning | Ngưỡng Critical | Loại cảnh báo (`type`) |
| :--- | :--- | :---: | :---: | :--- |
| `request_rate` | req/s | >= 100 | >= 150 | `HIGH_REQUEST_RATE` |
| `cpu_usage` | % | >= 70 | >= 85 | `HIGH_CPU_USAGE` |
| `ram_usage` | % | >= 75 | >= 90 | `HIGH_RAM_USAGE` |
| `network_in` | bytes/s | >= 5,000,000 | >= 10,000,000 | `HIGH_NETWORK_IN` |
| `network_out` | bytes/s | >= 5,000,000 | >= 10,000,000 | `HIGH_NETWORK_OUT` |

**Quy tắc kết hợp (giảm báo động giả):**
- Nếu **1 chỉ số** vượt ngưỡng: Phát sinh cảnh báo đơn lẻ (`WARNING` hoặc `CRITICAL`).
- Nếu có **từ 2 chỉ số trở lên đạt mức `CRITICAL` cùng lúc**: Hệ thống kết luận nghi ngờ DoS (`is_dos_suspected = True`) và phát sinh thêm cảnh báo tổng hợp `DOS_ATTACK_SUSPECTED` theo đúng chuẩn `alert_schema.py`.

## 3. Phương án Mitigation ban đầu bằng Nginx Rate Limiting
Cấu hình mẫu được lưu tại `config/nginx/rate_limit.conf`, sử dụng cơ chế **Leaky Bucket** của Nginx:
- **Giới hạn tần suất (`limit_req`):** Tối đa `10r/s` trên mỗi IP, cho phép `burst=20 nodelay` để không chặn nhầm người dùng bình thường tải nhiều tài nguyên cùng lúc.
- **Giới hạn kết nối (`limit_conn`):** Tối đa `20` kết nối đồng thời trên mỗi IP.
- **Mã phản hồi (`429 Too Many Requests`):** Tách biệt rõ các request bị chặn chủ động với lỗi quá tải hệ thống (`503`), phục vụ đo đạc hiệu quả trước và sau khi triển khai Mitigation.