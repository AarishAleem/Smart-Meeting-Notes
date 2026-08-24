from flask import Flask, request, jsonify
from pipeline import process_meeting
from werkzeug.utils import secure_filename
import sqlite3, json, os
from datetime import datetime

app = Flask(__name__)
UPLOAD_DIR = "uploads"
DB_PATH = "meetings.db"
ALLOWED = {".wav", ".mp3", ".m4a"}

os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS meetings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                transcript TEXT NOT NULL,
                summary TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.post("/api/meetings")
def create_meeting():
    if "audio" not in request.files:
        return jsonify({"error": "Please upload an audio file using the 'audio' field."}), 400

    audio = request.files["audio"]
    filename = secure_filename(audio.filename or "")
    extension = os.path.splitext(filename)[1].lower()

    if not filename or extension not in ALLOWED:
        return jsonify({"error": "Supported formats: WAV, MP3 and M4A."}), 400

    path = os.path.join(UPLOAD_DIR, filename)
    audio.save(path)

    try:
        result = process_meeting(path)
        summary = json.dumps(result["summary"], ensure_ascii=False)

        with get_db() as conn:
            cursor = conn.execute(
                "INSERT INTO meetings (filename, transcript, summary, created_at) VALUES (?, ?, ?, ?)",
                (filename, result["transcript"], summary, datetime.now().isoformat(timespec="seconds"))
            )
            meeting_id = cursor.lastrowid

        return jsonify({
            "id": meeting_id,
            "filename": filename,
            "transcript": result["transcript"],
            "summary": result["summary"]
        })
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

@app.get("/api/meetings")
def meetings():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT id, filename, created_at FROM meetings ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])

@app.get("/api/meetings/<int:meeting_id>")
def meeting_detail(meeting_id):
    with get_db() as conn:
        row = conn.execute(
            "SELECT id, filename, transcript, summary, created_at FROM meetings WHERE id = ?",
            (meeting_id,)
        ).fetchone()

    if row is None:
        return jsonify({"error": "Meeting not found"}), 404

    data = dict(row)
    data["summary"] = json.loads(data["summary"])
    return jsonify(data)

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
