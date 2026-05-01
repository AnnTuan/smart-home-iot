# Backend API Contract

Tài liệu này mô tả chuẩn API giữa frontend và backend của dự án `Smart-Home`.

## 1. Mục tiêu

Mục tiêu của contract này là:

- thống nhất format request/response
- giúp frontend và backend làm việc độc lập hơn
- dễ mock dữ liệu khi dev
- giảm sai lệch khi mở rộng feature

## 2. Base URL

### Development

```text
http://localhost:5000/api
```

## 3. Quy ước chung

### 3.1 Response format

Các API nên trả JSON theo format rõ ràng, nhất quán.

#### Success

```json
{
  "success": true,
  "data": {},
  "message": "Optional message"
}
```

#### Error

```json
{
  "success": false,
  "message": "Error message",
  "errors": []
}
```

### 3.2 HTTP status code

- `200`: thành công
- `201`: tạo mới thành công
- `204`: thành công nhưng không có nội dung
- `400`: request không hợp lệ
- `401`: chưa xác thực
- `403`: không có quyền
- `404`: không tìm thấy
- `500`: lỗi server

### 3.3 Naming convention

- URL dùng số nhiều cho resource: `/devices`, `/users`, `/rooms`
- field JSON dùng `camelCase` hoặc thống nhất theo quy ước dự án ngay từ đầu
- response nên ổn định, hạn chế đổi field vô cớ

## 4. Health API

### `GET /api/health`

Mục đích: kiểm tra backend đang chạy.

#### Response mẫu

```json
{
  "status": "ok",
  "service": "backend",
  "message": "Smart Home API is running"
}
```

## 5. Devices API

### `GET /api/devices`

Mục đích: lấy danh sách thiết bị.

#### Response mẫu

```json
{
  "items": [
    {
      "id": 1,
      "name": "Living Room Light",
      "status": "on"
    },
    {
      "id": 2,
      "name": "Bedroom AC",
      "status": "off"
    }
  ]
}
```

### Dự kiến mở rộng

Sau này có thể bổ sung thêm:

- `GET /api/devices/:id`
- `POST /api/devices`
- `PATCH /api/devices/:id`
- `DELETE /api/devices/:id`

## 6. Error contract đề xuất

Khi backend lỗi, nên trả format thống nhất như sau:

```json
{
  "success": false,
  "message": "Device not found",
  "errors": [
    {
      "field": "deviceId",
      "reason": "Invalid id"
    }
  ]
}
```

## 7. Frontend integration guideline

Frontend nên gọi API theo nguyên tắc:

- mọi request đi qua `src/services/`
- mọi URL base lấy từ biến môi trường `VITE_API_BASE_URL`
- component không tự hardcode endpoint nếu có thể tránh
- xử lý loading/error tại page hoặc hook, không để rải rác trong component con

## 8. Khi mở rộng project

Nếu có auth, device management, dashboard, thì nên tạo thêm nhóm endpoint:

- `/api/auth`
- `/api/users`
- `/api/rooms`
- `/api/devices`
- `/api/scenes`
- `/api/automation`

Mỗi nhóm nên có một file route riêng và một service tương ứng.
