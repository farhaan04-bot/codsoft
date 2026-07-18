"""
Train Controller
----------------

Handles all routes related to training the
LBPH Face Recognition model.
"""

from flask import Blueprint, render_template

from services.trainer import train_model

train_bp = Blueprint("train", __name__)


# ==========================================
# Display Training Page
# ==========================================
@train_bp.route("/train", methods=["GET"])
def train_page():
    """
    Display the model training page.
    """
    return render_template("train.html")


# ==========================================
# Train Face Recognition Model
# ==========================================
@train_bp.route("/train", methods=["POST"])
def start_training():
    """
    Train the LBPH Face Recognizer.
    """

    try:

        total_images, total_people = train_model()

        return render_template(
            "train_success.html",
            total_images=total_images,
            total_people=total_people
        )

    except Exception as error:

        return render_template(
            "train_error.html",
            error_message=str(error)
        )