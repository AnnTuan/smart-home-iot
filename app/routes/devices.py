from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.device import Device
from app.models.log import Log
from app.services.permission_service import check_permission

device_bp = Blueprint("devices", __name__)

@device_bp.route("/devices", methods=["GET"])
def get_devices():
    devices = Device.query.order_by(Device.id.asc()).all()

    return jsonify([
        {
            "id": d.id,
            "name": d.name,
            "room": d.room,
            "type": d.type,
            "status": d.status
        }
        for d in devices
    ])


@device_bp.route("/devices", methods=["POST"])
def add_device():
    data = request.json

    if not check_permission(data.get("role"), "add_device"):
        return jsonify({"message": "Bạn không có quyền thêm thiết bị"}), 403

    device = Device(
        name=data.get("name"),
        room=data.get("room"),
        type=data.get("type"),
        status="OFF"
    )

    db.session.add(device)
    db.session.commit()

    return jsonify({"message": "Thêm thiết bị thành công"})


@device_bp.route("/devices/<int:device_id>/control", methods=["PUT"])
def control_device(device_id):
    data = request.json

    if not check_permission(data.get("role"), "control_device"):
        return jsonify({"message": "Bạn không có quyền điều khiển thiết bị"}), 403

    status = data.get("status")

    if status not in ["ON", "OFF"]:
        return jsonify({"message": "Status phải là ON hoặc OFF"}), 400

    device = Device.query.get(device_id)

    if not device:
        return jsonify({"message": "Không tìm thấy thiết bị"}), 404

    device.status = status

    log = Log(
        username=data.get("username"),
        action=f"Chuyển trạng thái sang {status}",
        device_name=device.name
    )

    db.session.add(log)
    db.session.commit()

    return jsonify({
        "message": "Điều khiển thiết bị thành công",
        "device": device.name,
        "status": device.status
    })


@device_bp.route("/devices/<int:device_id>", methods=["DELETE"])
def delete_device(device_id):
    data = request.json

    if not check_permission(data.get("role"), "delete_device"):
        return jsonify({"message": "Bạn không có quyền xóa thiết bị"}), 403

    device = Device.query.get(device_id)

    if not device:
        return jsonify({"message": "Không tìm thấy thiết bị"}), 404

    db.session.delete(device)
    db.session.commit()

    return jsonify({"message": "Xóa thiết bị thành công"})