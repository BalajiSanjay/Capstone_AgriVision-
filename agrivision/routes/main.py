from flask import Blueprint, redirect, render_template, url_for

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def landing():
    return render_template("landing.html")


@main_bp.route("/home")
def home():
    return render_template("home.html")


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/uploads/<filename>")
def uploaded_file(filename):
    # images are saved under static/uploads
    return redirect(url_for("static", filename=f"uploads/{filename}"))
