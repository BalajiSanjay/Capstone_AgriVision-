# basic checks before i send image to the model
# (blurry / tiny / weird files waste time)

import numpy as np
from PIL import Image, UnidentifiedImageError

from agrivision.config import Config


def allowed_file(filename):
    if "." not in filename:
        return False
    ext = filename.rsplit(".", 1)[1].lower()
    return ext in Config.ALLOWED_EXTENSIONS


def is_blurry_image(img_path):
    # variance of pixel diffs - low = blurry-ish
    with Image.open(img_path) as img:
        gray = img.convert("L").resize((224, 224))
        arr = np.asarray(gray, dtype=np.float32)

    dx = np.diff(arr, axis=1)
    dy = np.diff(arr, axis=0)
    score = float(np.var(dx) + np.var(dy))
    return score < Config.BLUR_THRESHOLD


def is_low_quality_image(img_path):
    with Image.open(img_path) as img:
        gray = img.convert("L").resize((224, 224))
        arr = np.asarray(gray, dtype=np.float32)

    contrast = float(np.std(arr))
    brightness = float(np.mean(arr))

    # too flat or extreme brightness
    if contrast < Config.LOW_CONTRAST_THRESHOLD:
        return True
    if brightness < 25 or brightness > 245:
        return True
    return False


def validate_uploaded_image(filepath):
    try:
        with Image.open(filepath) as img:
            img.load()
            w, h = img.size
            if w < Config.MIN_IMAGE_WIDTH or h < Config.MIN_IMAGE_HEIGHT:
                return "too_small"
            if img.mode not in ("RGB", "RGBA", "L"):
                return "invalid_image"
    except (UnidentifiedImageError, OSError):
        return "invalid_image"

    if is_blurry_image(filepath):
        return "blurry"
    if is_low_quality_image(filepath):
        return "low_quality"
    return None
