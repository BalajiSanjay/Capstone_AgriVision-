# model loading + predict helpers
# i extract MobileNetV2 features then run our .h5 classifier

import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from agrivision.config import Config
from agrivision.data.class_names import CLASS_NAMES

# load once (slow if i do it every request)
_classifier = None
_feature_extractor = None


def _get_models():
    global _classifier, _feature_extractor

    if _classifier is None:
        _classifier = load_model(Config.MODEL_PATH)

    if _feature_extractor is None:
        # same setup as training notebook
        _feature_extractor = MobileNetV2(
            include_top=False,
            weights="imagenet",
            input_shape=(224, 224, 3),
            pooling="avg",
        )

    return _classifier, _feature_extractor


def preprocess_and_extract(img_path, target_size=(224, 224)):
    _, feature_extractor = _get_models()
    img = image.load_img(img_path, target_size=target_size)
    arr = image.img_to_array(img)
    arr = np.expand_dims(arr, axis=0)
    arr = preprocess_input(arr)
    feats = feature_extractor.predict(arr)
    return feats


def predict_image(img_path):
    classifier, _ = _get_models()
    features = preprocess_and_extract(img_path)
    preds = classifier.predict(features)[0]

    idx = int(np.argmax(preds))
    pred_class = CLASS_NAMES[idx]
    confidence = float(np.max(preds))
    return pred_class, confidence
