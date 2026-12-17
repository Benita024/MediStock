from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import mongo
from app.routes.health import health_bp
from app.routes.medicines import medicines_bp
from app.routes.suppliers import suppliers_bp
from app.routes.batches import batches_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={
        r"/api/*": {"origins": "http://localhost:5173"}
    })

    mongo.init_app(app)

    app.register_blueprint(health_bp)
    app.register_blueprint(medicines_bp)
    app.register_blueprint(suppliers_bp)
    app.register_blueprint(batches_bp)

    return app