# admin routes - users list + activity log
from flask import Blueprint, flash, redirect, render_template, request, url_for

from agrivision.auth import admin_required, get_logged_in_user, log_admin_action
from agrivision.extensions import db
from agrivision.models import AdminActivity, User

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/")
@admin_required
def dashboard():
    # counts exclude the admin account itself
    total_users = User.query.filter(User.role != "admin").count()
    active_users = User.query.filter(User.role != "admin", User.is_active == True).count()
    inactive_users = User.query.filter(User.role != "admin", User.is_active == False).count()
    recent = AdminActivity.query.order_by(AdminActivity.created_at.desc()).limit(8).all()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        active_users=active_users,
        inactive_users=inactive_users,
        recent_activity=recent,
    )


@admin_bp.route("/users")
@admin_required
def users():
    users_list = User.query.filter(User.role != "admin").order_by(User.created_at.desc()).all()
    return render_template("admin/users.html", users=users_list)


@admin_bp.route("/users/add", methods=["GET", "POST"])
@admin_required
def add_user():
    if request.method == "POST":
        name = (request.form.get("full_name") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        confirm = request.form.get("confirm_password") or ""

        if not name or not email or not password:
            flash("Fill all fields.", "error")
            return render_template("admin/user_form.html", mode="add", form_data=request.form)

        if password != confirm:
            flash("Passwords don't match.", "error")
            return render_template("admin/user_form.html", mode="add", form_data=request.form)

        if len(password) < 6:
            flash("Password should be 6+ characters.", "error")
            return render_template("admin/user_form.html", mode="add", form_data=request.form)

        if User.query.filter_by(email=email).first():
            flash("Email already used.", "error")
            return render_template("admin/user_form.html", mode="add", form_data=request.form)

        admin = get_logged_in_user()
        new_user = User(
            full_name=name,
            email=email,
            role="user",
            is_active=True,
            created_by=admin.id,
        )
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        log_admin_action(admin.id, "Add User", f"added {email}")
        flash(f"User {name} created.", "success")
        return redirect(url_for("admin.users"))

    return render_template("admin/user_form.html", mode="add", form_data={})


@admin_bp.route("/users/<int:user_id>/edit", methods=["GET", "POST"])
@admin_required
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.is_admin():
        flash("Can't edit admin from here.", "error")
        return redirect(url_for("admin.users"))

    if request.method == "POST":
        name = (request.form.get("full_name") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        is_active = request.form.get("is_active") == "on"

        if not name or not email:
            flash("Name and email required.", "error")
            return render_template(
                "admin/user_form.html", mode="edit", user=user, form_data=request.form
            )

        other = User.query.filter(User.email == email, User.id != user.id).first()
        if other:
            flash("That email belongs to someone else.", "error")
            return render_template(
                "admin/user_form.html", mode="edit", user=user, form_data=request.form
            )

        user.full_name = name
        user.email = email
        user.is_active = is_active
        if password:
            if len(password) < 6:
                flash("Password should be 6+ characters.", "error")
                return render_template(
                    "admin/user_form.html", mode="edit", user=user, form_data=request.form
                )
            user.set_password(password)

        db.session.commit()
        admin = get_logged_in_user()
        log_admin_action(admin.id, "Edit User", f"updated {email}")
        flash("User updated.", "success")
        return redirect(url_for("admin.users"))

    return render_template("admin/user_form.html", mode="edit", user=user, form_data={})


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.is_admin():
        flash("Can't delete admin account.", "error")
        return redirect(url_for("admin.users"))

    email = user.email
    db.session.delete(user)
    db.session.commit()

    admin = get_logged_in_user()
    log_admin_action(admin.id, "Delete User", f"removed {email}")
    flash("User deleted.", "success")
    return redirect(url_for("admin.users"))


@admin_bp.route("/activity")
@admin_required
def activity():
    page = request.args.get("page", 1, type=int)
    activities = AdminActivity.query.order_by(AdminActivity.created_at.desc()).paginate(
        page=page, per_page=15, error_out=False
    )
    return render_template("admin/activity.html", activities=activities)
