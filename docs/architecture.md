# Backend Architecture

Tài liệu này mô tả kiến trúc backend của dự án `Smart-Home` theo hướng Flask application factory, dễ maintain và dễ mở rộng.

## 1. Mục tiêu kiến trúc

Backend được thiết kế để:

- **Dễ mở rộng**: thêm feature mới không làm route phình to
- **Tách lớp rõ ràng**: route, service, model, schema mỗi lớp một nhiệm vụ
- **Dễ kiểm soát**: cấu trúc rõ ràng giúp onboarding nhanh
- **Dễ test**: business logic tách ra khỏi route để test đơn giản hơn

## 2. Cấu trúc kiến trúc hiện tại

```text
app/
├── __init__.py
├── config.py
├── extensions.py
├── models/
├── routes/
├── schemas/
└── services/
```

### Vai trò chính

- `routes/`: nhận request, validate đơn giản, trả response
- `services/`: xử lý nghiệp vụ chính
- `models/`: định nghĩa dữ liệu/domain object
- `schemas/`: serialize/deserialize/validate dữ liệu
- `extensions.py`: khởi tạo extension dùng chung
- `config.py`: cấu hình theo môi trường

## 3. Application factory

`app/__init__.py` dùng pattern `create_app()` để tạo Flask app.

Lợi ích:

- dễ test
- dễ truyền config khác nhau theo môi trường
- dễ đăng ký blueprint/extension theo module
- tránh tạo app global khó kiểm soát

Luồng khởi tạo:

1. Tạo Flask app
2. Load config
3. Init extension
4. Register blueprint
5. Return app instance

## 4. Luồng request khuyến nghị

Luồng xử lý chuẩn nên là:

1. Client gọi API vào `route`
2. `route` nhận request và chuyển dữ liệu vào `service`
3. `service` xử lý nghiệp vụ
4. `service` gọi `model` hoặc tầng dữ liệu nếu cần
5. `schema` serialize output trước khi trả response

Ví dụ:

- `GET /api/devices`
- `routes/devices.py` gọi `device_service`
- `device_service` lấy danh sách thiết bị
- `device_schema` chuẩn hoá JSON response

## 5. Quy ước chia thư mục

### `app/routes/`
Chứa các blueprint và endpoint.

Quy tắc:
- một file cho một nhóm chức năng
- route càng mỏng càng tốt
- không nhét logic nghiệp vụ lớn vào route

### `app/services/`
Chứa business logic.

Quy tắc:
- xử lý nghiệp vụ ở đây
- tránh lặp logic giữa nhiều route
- nếu logic liên quan data access, nên tách thêm repository khi cần

### `app/models/`
Chứa model dữ liệu.

Quy tắc:
- model thể hiện cấu trúc domain
- không để route/service phụ thuộc vào cách lưu trữ cụ thể nếu có thể tránh

### `app/schemas/`
Chứa schema cho dữ liệu vào/ra.

Quy tắc:
- dùng để chuẩn hoá response
- dùng để validate input nếu API phức tạp hơn

### `app/extensions.py`
Chứa instance extension được share toàn app.

Ví dụ hiện tại:
- `cors`

Sau này có thể thêm:
- `db`
- `migrate`
- `jwt`
- `cache`

### `app/config.py`
Chứa config cho từng môi trường.

Ví dụ:
- `Config`
- `DevelopmentConfig`
- `ProductionConfig`

## 6. Luồng thêm feature mới

Khi thêm một feature mới, khuyến nghị đi theo thứ tự:

1. Tạo model nếu feature có dữ liệu riêng
2. Tạo schema để chuẩn hoá/validate dữ liệu
3. Tạo service xử lý nghiệp vụ
4. Tạo route expose API
5. Nếu phức tạp hơn, tách repository/helper

## 7. Quy ước maintain

- Route không nên chứa business logic lớn.
- Service không nên trả response HTTP trực tiếp.
- Model nên tập trung vào domain data.
- Schema nên lo serialize/validate.
- Cấu hình và extension phải tách khỏi route để dễ kiểm soát vòng đời app.

## 8. Khi project lớn hơn

Nếu backend mở rộng mạnh, có thể bổ sung thêm các lớp sau:

- `repositories/`: lớp truy cập dữ liệu
- `middlewares/`: decorator, auth middleware, request hooks
- `utils/`: helper dùng chung
- `tests/`: test unit và integration

Kiến trúc hiện tại đã đủ tốt để phát triển từ giai đoạn đầu tới quy mô vừa mà không cần đổi cấu trúc quá sớm.
