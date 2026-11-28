
import gc
import numpy as np
import tensorflow as tf

from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input
)
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from agrivision.config import Config
from agrivision.data.class_names import CLASS_NAMES


# Keep TensorFlow from creating too many CPU threads
tf.config.threading.set_intra_op_parallelism_threads(1)
tf.config.threading.set_inter_op_parallelism_threads(1)


_classifier = None
_feature_extractor = None


def _get_models():
    global _classifier, _feature_extractor

    if _classifier is None:
        _classifier = load_model(
            Config.MODEL_PATH,
            compile=False
        )

    if _feature_extractor is None:
        _feature_extractor = MobileNetV2(
            include_top=False,
            weights="imagenet",
            input_shape=(224, 224, 3),
            pooling="avg"
        )

    return _classifier, _feature_extractor


def preprocess_and_extract(img_path, target_size=(224, 224)):
    _, feature_extractor = _get_models()

    img = None
    arr = None

    try:
        img = image.load_img(
            img_path,
            target_size=target_size,
            color_mode="rgb"
        )

        arr = image.img_to_array(img)
        arr = np.expand_dims(arr, axis=0)
        arr = preprocess_input(arr)

        # Extract MobileNetV2 features
        features = feature_extractor(
            arr,
            training=False
        ).numpy()

        return features

    finally:
        if img is not None:
            img.close()

        del img, arr
        gc.collect()


def predict_image(img_path):
    classifier, _ = _get_models()

    features = None
    predictions = None

    try:
        features = preprocess_and_extract(img_path)

        predictions = classifier(
            features,
            training=False
        ).numpy()[0]

        index = int(np.argmax(predictions))

        predicted_class = CLASS_NAMES[index]
        confidence = float(np.max(predictions))

        return predicted_class, confidence

    finally:
        del features, predictions
        gc.collect()
