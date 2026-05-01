# Backend Sitemap

Tài liệu này mô tả sitemap và vai trò từng thư mục trong phần `backend/` để người đọc repo có thể hiểu nhanh kiến trúc Flask.

## 1. Sitemap tổng quan

```text
backend/
├── .env.example
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   └── services/
├── docs/
│   └── sitemap.md
├── requirements.txt
└── run.py
```

## 2. Mô tả chức năng từng thư mục

### `app/`
Chứa toàn bộ source code Flask của backend.

### `app/__init__.py`
Application factory `create_app()`.
Nơi khởi tạo Flask app, load config, init extension và register blueprint.

### `app/config.py`
Chứa các class cấu hình theo môi trường như development và production.

### `app/extensions.py`
Chứa các extension dùng chung để tách khỏi phần khởi tạo app.

Ví dụ:
- `CORS`
- `SQLAlchemy`
- `Migrate`
- `JWTManager`

### `app/routes/`
Chứa toàn bộ route/blueprint của API.

Quy ước:
- Mỗi nhóm chức năng nên có một file riêng
- Route chỉ làm nhiệm vụ nhận request và trả response
- Business logic không đặt trực tiếp trong route

Ví dụ:
- `health.py`
- `devices.py`
- `auth.py`
- `users.py`

### `app/services/`
Chứa business logic.

Đây là nơi xử lý các rule nghiệp vụ, kết nối dữ liệu, gọi repository hoặc model.

Ví dụ:
- `device_service.py`
- `auth_service.py`
- `user_service.py`

### `app/models/`
Chứa model dữ liệu.

Nếu dùng ORM như SQLAlchemy, toàn bộ entity chính sẽ nằm ở đây.

Ví dụ:
- `user.py`
- `device.py`
- `room.py`

### `app/schemas/`
Chứa schema serialize/deserialize/validate dữ liệu.

Ví dụ:
- `device_schema.py`
- `user_schema.py`

## 3. Gợi ý luồng phát triển

Khi thêm feature mới, nên đi theo thứ tự:

1. Xác định model dữ liệu
2. Tạo schema nếu cần validate/serialize
3. Viết service xử lý nghiệp vụ
4. Tạo route để expose API
5. Ghi chú API vào docs nếu feature quan trọng

## 4. Quy ước maintain

- Route càng mỏng càng tốt.
- Logic nghiệp vụ để ở `services/`.
- Model chỉ đại diện cho dữ liệu.
- Schema chỉ lo chuyển đổi và validate dữ liệu.
- Các helper dùng chung nên tách riêng để tránh file route bị phình to.
