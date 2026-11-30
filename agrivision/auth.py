# login helpers + default admin setup
from functools import wraps

from flask import flash, redirect, request, session, url_for

from agrivision.extensions import db
from agrivision.models import AdminActivity, User


def get_logged_in_user():
    """return user from session, or None"""
    uid = session.get("user_id")
    if not uid:
        return None
    return User.query.get(uid)


def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        user = get_logged_in_user()
        if not user or not user.is_active:
            flash("Please login first.", "warning")
            return redirect(url_for("auth.login", next=request.path))
        return view_func(*args, **kwargs)

    return wrapper


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        user = get_logged_in_user()
        if not user or not user.is_admin():
            flash("Only admin can open this page.", "error")
            return redirect(url_for("auth.login"))
        return view_func(*args, **kwargs)

    return wrapper


def log_activity(actor_id, action, details=None):
    row = AdminActivity(admin_id=actor_id, action=action, details=details)
    db.session.add(row)
    db.session.commit()


def ensure_admin_exists():
    # if no admin yet, create one so we can login on first run
    # NOTE: change password later!!
    existing = User.query.filter_by(email="admin@gmail.com").first()
    if existing:
        return

    admin = User(
        full_name="Admin",
        email="admin@gmail.com",
        role="admin",
        is_active=True,
    )
    admin.set_password("Admin@123")
    db.session.add(admin)

    dummy_users = [
        {
            "full_name": "Sanjay",
            "email": "marganasanjay@gmail.com",
            "password": "Sanjay@123"
        },
         {
                    "full_name": "Dr. Kafi Rahman",
                    "email": "drkafirahman@gmail.com",
                    "password": "Drkafi@123"
                }
    ]
    for user_data in dummy_users:

        existing_user = User.query.filter_by(
            email=user_data["email"]
        ).first()

        if existing_user:
            continue

        user = User(
            full_name=user_data["full_name"],
            email=user_data["email"],
            role="user",
            is_active=True,
        )

        user.set_password(user_data["password"])
        db.session.add(user)
    db.session.commit()
    print("default admin and users  ready -> admin@gmail.com / Admin@123")
