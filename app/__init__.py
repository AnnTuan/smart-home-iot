from flask import Flask

from .config import Config


def create_app(config_class: type[Config] = Config) -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_class)

    @app.get("/")
    def home():
        return {"status": "ok", "message": "Smart Home backend is running"}

    return app
