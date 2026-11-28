import os

# project root (one level above this package)
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class Config:
    BASE_DIR = BASE_DIR
    # change this in production if needed
    SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "crop-pest-dev-key")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "agrivision.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    MODEL_PATH = os.path.join(BASE_DIR, "crop_pest_model.h5")

    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    # rough thresholds used in image checks
    BLUR_THRESHOLD = 40.0
    MIN_IMAGE_WIDTH = 120
    MIN_IMAGE_HEIGHT = 120
    LOW_CONTRAST_THRESHOLD = 18.0
