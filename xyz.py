from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime
print("THIS IS THE CORRECT APP FILE")

app = Flask(__name__)

FILE_PATH = "messages.json"


# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# CONTACT PAGE
# -----------------------------
@app.route("/contact")
def contact():
    return render_template("contact.html")


# -----------------------------
# CERTIFICATE PAGE
# -----------------------------
@app.route("/certificate")
def certificate():
    return render_template("certificate.html")


# -----------------------------
# PROJECT PAGE
# -----------------------------
@app.route("/project")
def project():
    return render_template("project.html")


# -----------------------------
# RESUME PAGE
# -----------------------------
@app.route("/resume")
def resume():
    return render_template("resume.html")


# -----------------------------
# FORM SUBMISSION
# -----------------------------
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    if not name or not email or not message:
        return "All fields are required!", 400

    new_message = {
        "id": int(datetime.now().timestamp()),
        "name": name,
        "email": email,
        "message": message,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    # Create file if not exists
    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w") as f:
            json.dump([], f)

    # Load existing messages
    try:
        with open(FILE_PATH, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(new_message)

    # Save messages
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)

    # Redirect back to contact page after submission
    return redirect(url_for("contact"))


# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
