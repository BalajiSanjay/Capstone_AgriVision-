# login / logout
from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from agrivision.auth import get_logged_in_user, log_activity
from agrivision.models import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # already in? bounce to the right place
    user = get_logged_in_user()
    if user:
        if user.is_admin():
            return redirect(url_for("admin.dashboard"))
        return redirect(url_for("predict.predict"))

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""

        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(password):
            flash("Wrong email or password.", "error")
            return render_template("login.html")

        if not user.is_active:
            flash("This account is disabled. Ask admin.", "error")
            return render_template("login.html")

        session["user_id"] = user.id
        session["user_role"] = user.role
        session["user_name"] = user.full_name

        log_activity(user.id, "Login", f"{user.full_name} ({user.email}) logged in")

        if user.is_admin():
            return redirect(url_for("admin.dashboard"))

        # optional ?next= from login_required
        next_page = request.args.get("next")
        if next_page:
            return redirect(next_page)
        return redirect(url_for("predict.predict"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    user = get_logged_in_user()
    if user:
        log_activity(user.id, "Logout", f"{user.full_name} ({user.email}) logged out")

    session.pop("user_id", None)
    session.pop("user_role", None)
    session.pop("user_name", None)
    flash("Logged out.", "success")
    return redirect(url_for("main.landing"))
