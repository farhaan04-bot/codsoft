"""
Recognize Controller
--------------------

Handles all routes related to
real-time face recognition.
"""

from flask import Blueprint, render_template

from services.recognizer import recognize_faces

recognize_bp = Blueprint("recognize", __name__)


# ==========================================
# Display Recognition Page
# ==========================================
@recognize_bp.route("/recognize", methods=["GET"])
def recognize_page():
    """
    Display the face recognition page.
    """
    return render_template("recognize.html")


# ==========================================
# Start Recognition
# ==========================================
@recognize_bp.route("/recognize", methods=["POST"])
def start_recognition():
    """
    Open webcam and start real-time face recognition.
    """

    try:

        recognize_faces()

        return render_template(
            "recognize_success.html"
        )

    except Exception as error:

        return render_template(
            "recognize_error.html",
            error_message=str(error)
        )