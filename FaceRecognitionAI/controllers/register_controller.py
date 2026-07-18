"""
Register Controller
"""

from flask import Blueprint, render_template, request
from services.register import capture_faces

register_bp = Blueprint("register", __name__)


@register_bp.route("/register", methods=["GET"])
def register_page():
    return render_template("register.html")


@register_bp.route("/register", methods=["POST"])
def start_registration():

    person_name = request.form["person_name"].strip()

    if not person_name:
        return "Please enter a valid name."

    total_images = capture_faces(person_name)

    return render_template(
    "register_success.html",
    person_name=person_name,
    total_images=total_images
)
    