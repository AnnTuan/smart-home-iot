from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.user import User

user_bp = Blueprint("users", __name__)

@user_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    username = data.get("username")
    password = data.get("password")
    role = data.get("role")

    if role not in ["admin", "owner", "member", "guest"]:
        return jsonify({"message": "Role không hợp lệ"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"message": "User đã tồn tại"}), 400

    user = User(username=username, password=password, role=role)
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "Đăng ký thành công"})


@user_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(
        username=data.get("username"),
        password=data.get("password")
    ).first()

    if not user:
        return jsonify({"message": "Sai tài khoản hoặc mật khẩu"}), 401

    return jsonify({
        "message": "Đăng nhập thành công",
        "username": user.username,
        "role": user.role
    })


@user_bp.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()

    return jsonify([
        {
            "id": u.id,
            "username": u.username,
            "role": u.role
        }
        for u in users
    ])