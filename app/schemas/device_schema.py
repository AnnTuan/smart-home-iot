def serialize_device(device: dict) -> dict:
    return {
        "id": device.get("id"),
        "name": device.get("name"),
        "status": device.get("status"),
    }
