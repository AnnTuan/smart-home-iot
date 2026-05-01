from app.extensions import db
from datetime import datetime

class Log(db.Model):
    __tablename__ = "logs"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    action = db.Column(db.Text)
    device_name = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)