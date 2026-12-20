import os
from flask import Flask, render_template
from config import Config
from extensions import db, login_manager
from models import User


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    os.makedirs(os.path.join(app.root_path, "instance"), exist_ok=True)
    os.makedirs(app.config["REPORTS_DIR"], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # ---- Blueprints ----
    from blueprints.auth.routes import auth_bp
    from blueprints.main.routes import main_bp
    from blueprints.prediction.routes import prediction_bp
    from blueprints.analytics.routes import analytics_bp
    from blueprints.admin.routes import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(prediction_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(admin_bp)

    # ---- Error handlers ----
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template("errors/500.html"), 500

    # ---- Jinja filters ----
    @app.template_filter("inr")
    def inr_format(value):
        try:
            value = float(value)
        except (TypeError, ValueError):
            return value
        if value >= 1_00_00_000:
            return f"₹{value / 1_00_00_000:.2f} Cr"
        if value >= 1_00_000:
            return f"₹{value / 1_00_000:.2f} L"
        return f"₹{value:,.0f}"

    @app.template_filter("inr_full")
    def inr_full(value):
        try:
            value = float(value)
        except (TypeError, ValueError):
            return value
        s = f"{value:,.0f}"
        return f"₹{s}"

    with app.app_context():
        db.create_all()
        _ensure_admin()

    return app


def _ensure_admin():
    from models import User
    if not User.query.filter_by(email="admin@valuationai.com").first():
        admin = User(
            full_name="System Administrator",
            email="admin@valuationai.com",
            phone="9999999999",
            city="Mumbai",
            is_admin=True,
        )
        admin.set_password("Admin@123")
        db.session.add(admin)
        db.session.commit()


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
