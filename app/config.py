import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Config:
    # Override in production: export SECRET_KEY="..."
    SECRET_KEY = os.environ.get("SECRET_KEY", "online-medicine-secret-key")
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    DELIVERY_FEE = 25.0
