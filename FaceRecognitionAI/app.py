"""
Main Flask Application
----------------------

This is the entry point of the AI Face Detection &
Recognition System.
"""

from flask import Flask

from config import SECRET_KEY

# Import Blueprints
from controllers.home_controller import home_bp
from controllers.detect_controller import detect_bp
from controllers.register_controller import register_bp
from controllers.train_controller import train_bp
from controllers.recognize_controller import recognize_bp


# ==========================================
# Create Flask App
# ==========================================

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY


# ==========================================
# Register Blueprints
# ==========================================

app.register_blueprint(home_bp)
app.register_blueprint(register_bp)
app.register_blueprint(detect_bp)
app.register_blueprint(train_bp)
app.register_blueprint(recognize_bp)


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":
    app.run(debug=True)