 🛡️ Nhận Diện Và Giảm Tải Sự Cố DoS Trong Môi Trường Thí Nghiệm
DoS Detection and Mitigation in an Experimental Environment

📖 Giới thiệu

Project ANM là dự án nghiên cứu và thực nghiệm về nhận diện, phân tích và giảm tải các sự cố từ chối dịch vụ (Denial of Service – DoS) trong môi trường mạng thí nghiệm độc lập.

Hệ thống tập trung nghiên cứu cơ chế cạn kiệt tài nguyên, theo dõi trạng thái hoạt động của Web Server và phân tích các dấu hiệu bất thường thông qua dữ liệu mạng và tài nguyên hệ thống.

Dự án hướng đến việc xây dựng một mô hình thực nghiệm có khả năng giám sát, nhận diện dấu hiệu quá tải và áp dụng các giải pháp giảm tải, đồng thời đánh giá hiệu quả dựa trên dữ liệu trước và sau khi triển khai.

Phạm vi thực nghiệm được giới hạn trong môi trường Lab do nhóm quản lý, sử dụng các kịch bản kiểm thử tải hợp lệ và có kiểm soát.

✨ Tính năng nổi bật

🌐 Web Server & Infrastructure

Xây dựng môi trường Web Server trên Ubuntu Linux.

Sử dụng Nginx để tiếp nhận và xử lý các yêu cầu HTTP.

Quản lý cấu hình máy chủ và các dịch vụ mạng.

Theo dõi trạng thái hoạt động và khả năng đáp ứng của Server.

📊 System Monitoring

Giám sát mức sử dụng CPU và RAM.

Theo dõi số lượng kết nối TCP và Socket.

Thu thập thông tin lưu lượng mạng.

Đo thời gian phản hồi HTTP (Latency).

🔍 DoS Detection

Phân tích sự thay đổi bất thường của tài nguyên hệ thống.

Theo dõi số lượng yêu cầu HTTP trong các khoảng thời gian.

Nhận diện các dấu hiệu quá tải thông qua nhiều chỉ số.

Ghi nhận và phân tích dữ liệu phục vụ quá trình đánh giá.

🛡️ DoS Mitigation

Triển khai cơ chế giới hạn tốc độ truy cập (Rate Limiting).

Kiểm soát số lượng yêu cầu HTTP trong khoảng thời gian xác định.

Hạn chế tình trạng quá tải tài nguyên máy chủ.

Theo dõi phản hồi của hệ thống sau khi áp dụng giải pháp.

📈 Performance Evaluation

Thực hiện kiểm thử tải bằng ApacheBench.

Thu thập dữ liệu trước và sau khi áp dụng giải pháp.

So sánh CPU, RAM, Socket và Latency.

Phân tích tỷ lệ lỗi HTTP và khả năng đáp ứng của Server.

Đánh giá ưu điểm, hạn chế và hiệu quả của từng giải pháp.
🏗️ System Architecture

Dự án được tổ chức thành các thành phần chức năng chính:

Component

Description

Web Server

Tiếp nhận và xử lý yêu cầu HTTP

Monitoring

Thu thập thông số tài nguyên hệ thống

Detection

Phân tích và nhận diện dấu hiệu quá tải

Mitigation

Triển khai giải pháp giảm tải

Evaluation

Đánh giá hiệu quả qua dữ liệu thực nghiệm

🛠️ Technology Stack

Technology

Purpose

Ubuntu Linux

Operating System

Nginx

Web Server

Python

Monitoring & Development

ApacheBench

HTTP Load Benchmarking

Prometheus

Metrics Collection

Grafana

Monitoring & Visualization

Git & GitHub

Source Code Management

👥 Team Members

Member

Responsibility

Quang Vũ

Server & Infrastructure

Thúy Vy

System Monitoring

Đức Hòa

DoS Detection & Mitigation

