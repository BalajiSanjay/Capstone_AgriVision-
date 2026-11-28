# predict page - upload leaf -> run model -> show advice
import os

from flask import Blueprint, current_app, render_template, request
from werkzeug.utils import secure_filename

from agrivision.auth import login_required
from agrivision.services.advice import get_advice, get_pesticide_heading, is_healthy_prediction
from agrivision.services.image_quality import allowed_file, validate_uploaded_image
from agrivision.services.prediction import predict_image

predict_bp = Blueprint("predict", __name__)


@predict_bp.route("/predict", methods=["GET", "POST"])
@login_required
def predict():
    if request.method != "POST":
        return render_template("predict.html")

    if "file" not in request.files:
        return render_template("predict.html", error_code="no_file")

    file = request.files["file"]
    if file.filename == "":
        return render_template("predict.html", error_code="no_file")

    if not allowed_file(file.filename):
        return render_template("predict.html", error_code="bad_format")

    filename = secure_filename(file.filename)
    if not filename:
        return render_template("predict.html", error_code="bad_format")

    filepath = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    # quality gate (blur / size etc)
    validation_error = validate_uploaded_image(filepath)
    if validation_error:
        if os.path.exists(filepath):
            os.remove(filepath)
        return render_template("predict.html", error_code=validation_error)

    pred_class, confidence = predict_image(filepath)
    advice = get_advice(pred_class)

    return render_template(
        "predict.html",
        filename=filename,
        pred_class=pred_class,
        confidence=f"{confidence * 100:.2f}%",
        show_confidence=not is_healthy_prediction(pred_class, advice),
        advice=advice,
        display_advice=advice,
        pesticide_heading=get_pesticide_heading(advice["category"]),
    )
