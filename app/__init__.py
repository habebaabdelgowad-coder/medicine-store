import os

from flask import Flask

from .config import Config
from .core.database import init_db
from .modules.admin.routes import bp as admin_bp
from .modules.allergies.routes import bp as allergies_bp
from .modules.auth.routes import bp as auth_bp
from .modules.cart.routes import bp as cart_bp
from .modules.catalog.routes import bp as catalog_bp
from .modules.chatbot.routes import bp as chatbot_bp
from .modules.checkout.routes import bp as checkout_bp
from .modules.inventory.routes import bp as inventory_bp
from .modules.main.routes import bp as main_bp
from .modules.orders.routes import bp as orders_bp
from .modules.prescriptions.routes import bp as prescriptions_bp

BLUEPRINTS = [
    main_bp, auth_bp, catalog_bp, allergies_bp, cart_bp, checkout_bp,
    orders_bp, prescriptions_bp, inventory_bp, admin_bp, chatbot_bp,
]


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    init_db()
    for bp in BLUEPRINTS:
        app.register_blueprint(bp)
    return app
