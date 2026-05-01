from flask import Flask, request, jsonify
from flask_cors import CORS
from database import get_connection

app = Flask(__name__)
CORS(app)

# =========================
# PHÂN QUYỀN ROLE
# =========================

permissions = {
    "admin": [
        "add_user",
        "add_device",
        "delete_device",
        "control_device",
        "view_sensor",
        "view_log"
    ],
    "owner": [
        "add_device",
        "control_device",
        "view_sensor",
        "view_log"
    ],
    "member": [
        "control_device",
        "view_sensor"
    ],
    "guest": [
        "view_sensor"
    ]
}

def check_permission(role, action):
    return action in permissions.get(role, [])


# =========================
# TEST SERVER
# =========================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Smart Home IoT Backend PostgreSQL đang chạy"
    })


# =========================
# ĐĂNG KÝ USER
# =========================

@app.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    password = data.get("password")
    role = data.get("role")

    if not username or not password or not role:
        return jsonify({"message": "Thiếu username, password hoặc role"}), 400

    if role not in ["admin", "owner", "member", "guest"]:
        return jsonify({"message": "Role không hợp lệ"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
            (username, password, role)
        )
        conn.commit()

        return jsonify({
            "message": "Đăng ký thành công",
            "username": username,
            "role": role
        })

    except Exception as e:
        conn.rollback()
        return jsonify({
            "message": "Đăng ký thất bại",
            "error": str(e)
        }), 400

    finally:
        cursor.close()
        conn.close()


# =========================
# ĐĂNG NHẬP
# =========================

@app.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT username, role FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        return jsonify({
            "message": "Đăng nhập thành công",
            "username": user[0],
            "role": user[1]
        })

    return jsonify({"message": "Sai tài khoản hoặc mật khẩu"}), 401


# =========================
# LẤY DANH SÁCH USER
# =========================

@app.route("/users", methods=["GET"])
def get_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, username, role FROM users ORDER BY id ASC")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    result = []

    for u in users:
        result.append({
            "id": u[0],
            "username": u[1],
            "role": u[2]
        })

    return jsonify(result)


# =========================
# THÊM THIẾT BỊ
# =========================

@app.route("/devices", methods=["POST"])
def add_device():
    data = request.json

    role = data.get("role")

    if not check_permission(role, "add_device"):
        return jsonify({"message": "Bạn không có quyền thêm thiết bị"}), 403

    name = data.get("name")
    room = data.get("room")
    device_type = data.get("type")

    if not name:
        return jsonify({"message": "Thiếu tên thiết bị"}), 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO devices (name, room, type, status) VALUES (%s, %s, %s, %s)",
        (name, room, device_type, "OFF")
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Thêm thiết bị thành công",
        "device": name
    })


# =========================
# XEM DANH SÁCH THIẾT BỊ
# =========================

@app.route("/devices", methods=["GET"])
def get_devices():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, room, type, status
        FROM devices
        ORDER BY id ASC
    """)

    devices = cursor.fetchall()

    cursor.close()
    conn.close()

    result = []

    for d in devices:
        result.append({
            "id": d[0],
            "name": d[1],
            "room": d[2],
            "type": d[3],
            "status": d[4]
        })

    return jsonify(result)


# =========================
# ĐIỀU KHIỂN THIẾT BỊ
# =========================

@app.route("/devices/<int:device_id>/control", methods=["PUT"])
def control_device(device_id):
    data = request.json

    username = data.get("username")
    role = data.get("role")
    status = data.get("status")

    if status not in ["ON", "OFF"]:
        return jsonify({"message": "Status phải là ON hoặc OFF"}), 400

    if not check_permission(role, "control_device"):
        return jsonify({"message": "Bạn không có quyền điều khiển thiết bị"}), 403

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM devices WHERE id=%s",
        (device_id,)
    )

    device = cursor.fetchone()

    if not device:
        cursor.close()
        conn.close()
        return jsonify({"message": "Không tìm thấy thiết bị"}), 404

    device_name = device[0]

    cursor.execute(
        "UPDATE devices SET status=%s WHERE id=%s",
        (status, device_id)
    )

    cursor.execute(
        "INSERT INTO logs (username, action, device_name) VALUES (%s, %s, %s)",
        (username, f"Chuyển trạng thái sang {status}", device_name)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Điều khiển thiết bị thành công",
        "device": device_name,
        "status": status
    })


# =========================
# XÓA THIẾT BỊ
# =========================

@app.route("/devices/<int:device_id>", methods=["DELETE"])
def delete_device(device_id):
    data = request.json

    role = data.get("role")

    if not check_permission(role, "delete_device"):
        return jsonify({"message": "Bạn không có quyền xóa thiết bị"}), 403

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM devices WHERE id=%s",
        (device_id,)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Xóa thiết bị thành công"})


# =========================
# GỬI DỮ LIỆU CẢM BIẾN
# Arduino gửi vào đây
# =========================

@app.route("/sensor", methods=["POST"])
def add_sensor_data():
    data = request.json

    sensor_name = data.get("sensor_name")
    value = data.get("value")
    unit = data.get("unit")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO sensor_data (sensor_name, value, unit) VALUES (%s, %s, %s)",
        (sensor_name, value, unit)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({
        "message": "Đã lưu dữ liệu cảm biến",
        "sensor_name": sensor_name,
        "value": value,
        "unit": unit
    })


# =========================
# XEM DỮ LIỆU CẢM BIẾN
# =========================

@app.route("/sensor", methods=["GET"])
def get_sensor_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, sensor_name, value, unit, created_at
        FROM sensor_data
        ORDER BY created_at DESC
        LIMIT 50
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    result = []

    for r in rows:
        result.append({
            "id": r[0],
            "sensor_name": r[1],
            "value": r[2],
            "unit": r[3],
            "created_at": str(r[4])
        })

    return jsonify(result)


# =========================
# XEM LOG
# =========================

@app.route("/logs", methods=["GET"])
def get_logs():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, username, action, device_name, created_at
        FROM logs
        ORDER BY created_at DESC
        LIMIT 50
    """)

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    result = []

    for r in rows:
        result.append({
            "id": r[0],
            "username": r[1],
            "action": r[2],
            "device_name": r[3],
            "created_at": str(r[4])
        })

    return jsonify(result)


# =========================
# TỰ ĐỘNG HÓA
# =========================

@app.route("/automation/check", methods=["POST"])
def automation_check():
    data = request.json

    temperature = data.get("temperature")
    gas = data.get("gas")
    light = data.get("light")
    motion = data.get("motion")

    actions = []

    if temperature is not None and temperature > 30:
        actions.append("Nhiệt độ cao - bật quạt hoặc máy lạnh")

    if gas is not None and gas > 400:
        actions.append("Phát hiện khí gas - bật quạt hút và cảnh báo")

    if light is not None and light < 200:
        actions.append("Trời tối - bật đèn")

    if motion == 1:
        actions.append("Có chuyển động - bật đèn hành lang")

    return jsonify({
        "message": "Kiểm tra tự động hóa thành công",
        "actions": actions
    })


# =========================
# CHẠY SERVER
# =========================

if __name__ == "__main__":
    app.run(debug=True, port=5000)