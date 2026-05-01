from flask import Blueprint, request, jsonify

automation_bp = Blueprint("automation", __name__)

@automation_bp.route("/automation/check", methods=["POST"])
def check_automation():
    data = request.json

    temperature = data.get("temperature")
    gas = data.get("gas")
    light = data.get("light")
    motion = data.get("motion")

    actions = []

    if temperature is not None and float(temperature) > 30:
        actions.append("Nhiệt độ cao - bật quạt hoặc máy lạnh")

    if gas is not None and float(gas) > 400:
        actions.append("Phát hiện khí gas - bật quạt hút và cảnh báo")

    if light is not None and float(light) < 200:
        actions.append("Trời tối - bật đèn")

    if int(motion or 0) == 1:
        actions.append("Có chuyển động - bật đèn hành lang")

    return jsonify({
        "message": "Kiểm tra tự động hóa thành công",
        "actions": actions
    })