
from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename
from predict import predict
from flask import Flask, render_template, request, url_for

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = os.path.join("static", "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create upload folder automatically if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Allowed image formats
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def upload():

    if "image" not in request.files:
        return "No file selected."

    file = request.files["image"]

    if file.filename == "":
        return "Please choose an image."

    if file and allowed_file(file.filename):

        filename = secure_filename(file.filename)

        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

        file.save(filepath)

        result, confidence = predict(filepath)

        return render_template(
            "result.html",
            image=filepath,
            result=result,
            confidence=round(float(confidence), 2)
        )

    return "Only PNG, JPG and JPEG files are allowed."


if __name__ == "__main__":
    app.run(debug=True)