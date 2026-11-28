import os

from flask import Flask

from agrivision.auth import ensure_admin_exists, get_logged_in_user
from agrivision.config import Config
from agrivision.extensions import db
from agrivision.routes import register_blueprints


def create_app(config_class=Config):
    # templates + static are in project root folder
    app = Flask(
        __name__,
        template_folder=os.path.join(Config.BASE_DIR, "templates"),
        static_folder=os.path.join(Config.BASE_DIR, "static"),
    )
    app.config.from_object(config_class)

    # uploads folder (create if missing)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    db.init_app(app)
    register_blueprints(app)

    @app.context_processor
    def inject_globals():
        # available in every template
        return {"current_user": get_logged_in_user()}

    with app.app_context():
        db.create_all()
        ensure_admin_exists()

    return app
