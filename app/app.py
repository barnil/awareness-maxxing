import os
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import uuid

from app.utils import (
    download_video,
    generate_final_reel,
    UPLOAD_DIR
)

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_DIR


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        message = request.form.get("message", "").strip()
        video_source = request.form.get("video_source")

        if not message:
            return render_template(
                "index.html",
                error="Please enter an awareness message."
            )

        video_path = None

        if video_source == "youtube":
            youtube_url = request.form.get("youtube_url", "").strip()

            if not youtube_url:
                return render_template(
                    "index.html",
                    error="Please enter a YouTube URL."
                )

            unique_name = f"{uuid.uuid4()}.mp4"

            video_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                unique_name
            )

            download_video(youtube_url, video_path)

        elif video_source == "local":
            uploaded_file = request.files.get("video_file")

            if not uploaded_file or uploaded_file.filename == "":
                return render_template(
                    "index.html",
                    error="Please upload a video file."
                )

            filename = secure_filename(uploaded_file.filename)

            video_path = os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )

            uploaded_file.save(video_path)

        else:
            return render_template(
                "index.html",
                error="Invalid video source selected."
            )

        category, final_video_path = generate_final_reel(
            message,
            video_path
        )

        return render_template(
            "index.html",
            category=category,
            video_path=final_video_path
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)