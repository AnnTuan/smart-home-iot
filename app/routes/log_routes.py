from flask import Blueprint, jsonify
from app.models.log import Log

log_bp = Blueprint("logs", __name__)

@log_bp.route("/logs", methods=["GET"])
def get_logs():
    logs = Log.query.order_by(Log.created_at.desc()).limit(50).all()

    return jsonify([
        {
            "id": l.id,
            "username": l.username,
            "action": l.action,
            "device_name": l.device_name,
            "created_at": str(l.created_at)
        }
        for l in logs
    ])