from flask import Flask
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.upload import upload_bp
from models import init_db
from utils.background import start_background_thread

def create_app():
    app = Flask(__name__)
    app.secret_key = "supersecretkey_change_this"  # შეცვალე რეალურ გარემოში

    # Initialize DB
    init_db()

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)

    # Background worker
    start_background_thread(app)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, threaded=True)
