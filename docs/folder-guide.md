# Backend Folder Guide

Tài liệu này mô tả chi tiết chức năng từng folder trong `backend/`.

## Root level

- `run.py`: entrypoint để chạy Flask app.
- `requirements.txt`: dependency Python.
- `.env.example`: biến môi trường mẫu.

## `app/`

Chứa toàn bộ source Flask.

### `app/__init__.py`
Nơi khởi tạo Flask app bằng application factory.

Nhiệm vụ chính:
- tạo app instance
- load config
- init extension
- register blueprint

### `app/config.py`
Chứa cấu hình theo môi trường.

Ví dụ:
- `Config`
- `DevelopmentConfig`
- `ProductionConfig`

### `app/extensions.py`
Chứa các extension dùng chung.

Ví dụ:
- `cors`
- sau này có thể thêm `db`, `migrate`, `jwt`, `mail`

### `app/routes/`

Chứa toàn bộ API routes.

Quy ước:
- một file cho một nhóm chức năng
- route chỉ làm nhiệm vụ nhận request và trả response
- không để business logic phức tạp trong route

Ví dụ:
- `health.py`
- `devices.py`
- `auth.py`
- `users.py`

### `app/services/`

Chứa business logic.

Dùng cho:
- tính toán
- xử lý nghiệp vụ
- gọi repository/database layer
- gom logic dùng lại giữa nhiều route

### `app/models/`

Chứa model dữ liệu.

Nếu dùng ORM, đây là nơi đặt các entity chính của hệ thống.

### `app/schemas/`

Chứa schema để serialize/deserialize/validate.

Dùng cho:
- chuyển object thành JSON
- validate input/output
- chuẩn hoá response

## Quy ước mở rộng

Nếu backend lớn hơn, nên thêm:

- `app/repositories/`: truy cập dữ liệu riêng biệt
- `app/utils/`: helper dùng chung
- `app/middlewares/`: xử lý middleware/custom decorators
- `tests/`: test cho API và business logic
