from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from services.whisper_service import transcribe_audio
from services.gemini_service import generate_summary
from flask import send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.security import generate_password_hash

from database import (
    create_table,
    create_user_table,
    save_user,
    get_user_by_email,
    save_meeting,
    get_meetings,
    delete_meeting
)

app = Flask(__name__)
CORS(app)

# Create database table
create_table()
create_user_table()

# -----------------------------
# Folder Configuration
# -----------------------------
UPLOAD_FOLDER = "uploads"
TRANSCRIPT_FOLDER = "transcript"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(TRANSCRIPT_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# -----------------------------
# Home Route
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "AI Meeting Intelligence Backend Running"
    })

@app.route("/register", methods=["POST"])
def register():

    try:

        data = request.get_json()

        name = data.get("name")
        email = data.get("email")
        password = data.get("password")

        # Check if all fields are provided
        if not name or not email or not password:

            return jsonify({
                "success": False,
                "message": "All fields are required."
            }), 400

        # Check if email already exists
        existing_user = get_user_by_email(email)

        if existing_user:

            return jsonify({
                "success": False,
                "message": "Email already registered."
            }), 409

        # Hash password
        hashed_password = generate_password_hash(password)

        # Save user
        save_user(
            name,
            email,
            hashed_password
        )

        return jsonify({
            "success": True,
            "message": "User registered successfully."
        })

    except Exception as e:

        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route("/login", methods=["POST"])
def login():

    try:

        data = request.get_json()

        email = data.get("email")
        password = data.get("password")

        # Find user
        user = get_user_by_email(email)

        if not user:

            return jsonify({
                "success": False,
                "message": "User not found."
            }), 404

        # user[3] is the hashed password
        if check_password_hash(user[3], password):

            return jsonify({
                "success": True,
                "message": "Login successful.",
                "user": {
                    "id": user[0],
                    "name": user[1],
                    "email": user[2]
                }
            })

        else:

            return jsonify({
                "success": False,
                "message": "Invalid password."
            }), 401

    except Exception as e:

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500

@app.route("/uploads/<filename>")
def play_audio(filename):

    return send_from_directory(
        "uploads",
        filename
    )

# -----------------------------
# Upload Route
# -----------------------------
@app.route("/upload", methods=["POST"])
def upload_audio():

    try:

        # Check file
        # Check file
        if "audio" not in request.files:
            return jsonify({
                "error": "No audio file uploaded"
            }), 400

        # Get logged-in user id
        user_id = request.form.get("user_id")

        if not user_id:
            return jsonify({
                "success": False,
                "message": "User ID is required."
            }), 400

        file = request.files["audio"]

        if file.filename == "":
            return jsonify({
                "error": "No file selected"
            }), 400

        # Save uploaded audio
        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        print("\n========== AUDIO SAVED ==========")
        print(filepath)

        # -----------------------------
        # Whisper Transcription
        # -----------------------------
        transcript = transcribe_audio(filepath)

        print("\n========== TRANSCRIPT ==========")
        print(transcript)

        # Save transcript
        transcript_path = os.path.join(
            TRANSCRIPT_FOLDER,
            "transcript.txt"
        )

        with open(
            transcript_path,
            "w",
            encoding="utf-8"
        ) as f:
            f.write(transcript)

        # -----------------------------
        # Gemini Summary
        # -----------------------------
        try:
            summary = generate_summary(transcript)

        except Exception as e:
            print("\n========== GEMINI ERROR ==========")
            print(str(e))

            summary = f"""
Summary generation failed.

Reason:
{str(e)}

Transcript has been successfully generated and stored.
"""

        print("\n========== SUMMARY ==========")
        print(summary)

        # -----------------------------
        # Save Meeting to Database
        # -----------------------------
        save_meeting(
    int(user_id),
    file.filename,
    transcript,
    summary
)

        # -----------------------------
        # Response
        # -----------------------------
        return jsonify({
            "success": True,
            "message": "Meeting processed successfully",
            "transcript": transcript,
            "summary": summary
        })

    except Exception as e:

        print("\n========== ERROR ==========")
        print(str(e))

        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# -----------------------------
# Meeting History
# -----------------------------
@app.route("/meetings/<int:user_id>", methods=["GET"])
def meetings(user_id):

    data = get_meetings(user_id)

    meeting_list = []

    for row in data:

        meeting_list.append({

            "id": row[0],
            "user_id": row[1],
            "filename": row[2],
            "transcript": row[3],
            "summary": row[4],
            "created_at": row[5]

        })

    return jsonify(meeting_list)

# -----------------------------
# Delete Meeting
# -----------------------------
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete(id):

    delete_meeting(id)

    return jsonify({
        "message": "Meeting deleted successfully"
    })


# -----------------------------
# Run Flask Server
# -----------------------------
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )