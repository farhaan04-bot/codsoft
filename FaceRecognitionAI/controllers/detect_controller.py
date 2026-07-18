import os
import uuid
import cv2

from flask import Blueprint, render_template, request
from werkzeug.utils import secure_filename

from config import UPLOAD_FOLDER, OUTPUT_FOLDER
from services.detector import FaceDetector

detect_bp = Blueprint("detect", __name__)

detector = FaceDetector()


@detect_bp.route("/detect", methods=["GET", "POST"])
def detect():

    if request.method == "POST":

        file = request.files.get("image")

        if file is None or file.filename == "":
            return render_template(
                "detect.html",
                error="Please select an image."
            )

        filename = f"{uuid.uuid4().hex}_{secure_filename(file.filename)}"

        upload_path = os.path.join(
            UPLOAD_FOLDER,
            filename
        )

        file.save(upload_path)

        image = cv2.imread(upload_path)

        faces, output = detector.detect_faces(image)

        output_filename = f"result_{filename}"

        output_path = os.path.join(
            OUTPUT_FOLDER,
            output_filename
        )

        cv2.imwrite(output_path, output)

        return render_template(
            "detect.html",
            uploaded_image=filename,
            output_image=output_filename,
            face_count=len(faces)
        )

    return render_template("detect.html")