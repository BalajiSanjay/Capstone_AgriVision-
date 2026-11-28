from agrivision.routes.admin import admin_bp
from agrivision.routes.auth import auth_bp
from agrivision.routes.main import main_bp
from agrivision.routes.predict import predict_bp


def register_blueprints(app):
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(predict_bp)
