
import numpy as np
from PIL import Image, UnidentifiedImageError

from agrivision.config import Config


def allowed_file(filename):
    if "." not in filename:
        return False

    ext = filename.rsplit(".", 1)[1].lower()
    return ext in Config.ALLOWED_EXTENSIONS


def validate_uploaded_image(filepath):

    try:
        with Image.open(filepath) as img:

            img.load()

            width, height = img.size

            if width < Config.MIN_IMAGE_WIDTH or height < Config.MIN_IMAGE_HEIGHT:
                return "too_small"

            if img.mode not in ("RGB", "RGBA", "L"):
                return "invalid_image"

            # Resize once for the quality checks
            gray = img.convert("L").resize((224, 224))
            arr = np.asarray(gray, dtype=np.float32)

            dx = np.diff(arr, axis=1)
            dy = np.diff(arr, axis=0)

            blur_score = float(np.var(dx) + np.var(dy))

            if blur_score < Config.BLUR_THRESHOLD:
                return "blurry"

            contrast = float(np.std(arr))
            brightness = float(np.mean(arr))

            if contrast < Config.LOW_CONTRAST_THRESHOLD:
                return "low_quality"

            if brightness < 25 or brightness > 245:
                return "low_quality"

            return None

    except (UnidentifiedImageError, OSError, ValueError):
        return "invalid_image"
