# Smart Meeting Notes

An AI-powered meeting transcription and summarization application that converts meeting audio into a structured transcript, summary, and key discussion points.

The application uses **Faster-Whisper** for speech-to-text transcription and **Ollama with Llama 3.2** for AI-powered meeting summarization.

---

## 🎥 Project Demonstration Video

A complete video demonstration of the project, including the application workflow and functionality, is available at the following link:

**[▶️ Watch the Project Demonstration Video](https://drive.google.com/file/d/1BrNhbHtj4TZLrmWWOphivAHi9IFnxEUO/view?usp=sharing)**

> **Note:** Make sure the Google Drive file sharing permission is set to **"Anyone with the link – Viewer"** so that the video can be accessed by the reviewer.

---

## 📌 Project Overview

**Smart Meeting Notes** is designed to simplify the process of documenting meetings.

Instead of manually listening to a meeting recording and preparing notes, the application automatically:

1. Accepts a meeting audio recording.
2. Converts the audio into text using Faster-Whisper.
3. Sends the transcript to an AI language model through Ollama.
4. Generates a concise meeting summary.
5. Extracts important key points from the discussion.
6. Stores meeting information in a SQLite database.
7. Displays the results through a Streamlit web interface.

---

## ✨ Features

* 🎙️ Upload meeting audio files
* 📝 Automatic speech-to-text transcription
* 🤖 AI-powered meeting summarization
* 📌 Automatic extraction of key points
* 💾 SQLite database storage
* 📚 Previous meeting history
* 🌐 Flask REST API
* 🖥️ Streamlit-based user interface
* 🔒 Local AI processing using Ollama
* ⚡ Faster-Whisper based transcription

---

## 🏗️ Application Architecture

```text
                    ┌─────────────────────┐
                    │     User / Browser  │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Streamlit Frontend  │
                    │     Port 8501       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Flask API       │
                    │     Port 5000       │
                    └──────────┬──────────┘
                               │
                    ┌──────────┴──────────┐
                    │                     │
                    ▼                     ▼
          ┌─────────────────┐    ┌─────────────────┐
          │ Faster-Whisper  │    │     Ollama      │
          │ Transcription   │    │   Llama 3.2     │
          └────────┬────────┘    └────────┬────────┘
                   │                      │
                   └──────────┬───────────┘
                              ▼
                    ┌─────────────────────┐
                    │ Meeting Summary &   │
                    │    Key Points       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   SQLite Database   │
                    └─────────────────────┘
```

---

## 🔄 Application Workflow

```text
User uploads audio
        ↓
Streamlit frontend
        ↓
Flask REST API
        ↓
Audio validation
        ↓
Faster-Whisper transcription
        ↓
Meeting transcript
        ↓
Ollama / Llama 3.2
        ↓
AI-generated summary
        ↓
Key points extraction
        ↓
SQLite database
        ↓
Results displayed in Streamlit
```

---

## 🛠️ Technology Stack

| Technology     | Purpose                      |
| -------------- | ---------------------------- |
| Python         | Core programming language    |
| Flask          | Backend REST API             |
| Streamlit      | Frontend web interface       |
| Faster-Whisper | Speech-to-text transcription |
| Ollama         | Local LLM runtime            |
| Llama 3.2      | Meeting summarization        |
| SQLite         | Meeting data storage         |
| Requests       | API communication            |

---

## 📂 Project Structure

```text
Smart-Meeting-Notes/
│
├── .gitignore
├── README.md
├── requirements.txt
│
├── app.py
├── frontend.py
├── pipeline.py
├── summarize.py
├── transcribe.py
│
└── uploads/
```

### File Description

| File               | Description                                          |
| ------------------ | ---------------------------------------------------- |
| `app.py`           | Flask backend and REST API endpoints                 |
| `frontend.py`      | Streamlit user interface                             |
| `pipeline.py`      | Coordinates transcription and summarization workflow |
| `transcribe.py`    | Handles Faster-Whisper transcription                 |
| `summarize.py`     | Handles Ollama-based summarization                   |
| `requirements.txt` | Python dependencies                                  |
| `uploads/`         | Temporary location for uploaded meeting audio        |
| `README.md`        | Project documentation                                |

---

# ⚙️ Installation and Setup

## Prerequisites

Before running the application, install the following:

* Python 3.12 or compatible Python version
* Ollama
* Git

---

## 1. Clone the Repository

```bash
git clone <repository-url>
cd Smart-Meeting-Notes
```

Replace `<repository-url>` with the GitHub repository URL.

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

---

## 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

# 🤖 Ollama Setup

Install Ollama on your system and verify the installation:

```bash
ollama --version
```

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

Verify that the model is installed:

```bash
ollama list
```

You should see:

```text
llama3.2:3b
```

You can also test the model directly:

```bash
ollama run llama3.2:3b
```

Then enter:

```text
Say hello in one sentence.
```

Exit Ollama using:

```text
/bye
```

---

# 🚀 Running the Application

The application consists of two main components:

1. Flask backend
2. Streamlit frontend

Both need to be running.

---

## 1. Start the Flask Backend

Open a terminal in the project directory:

```bash
python app.py
```

The Flask API will run at:

```text
http://127.0.0.1:5000
```

---

## 2. Check Backend Health

Open another terminal and run:

```bash
curl http://127.0.0.1:5000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

---

## 3. Start the Streamlit Frontend

In another terminal:

```bash
streamlit run frontend.py
```

The application will normally be available at:

```text
http://localhost:8501
```

Open the URL in your browser if it does not open automatically.

---

# 🎙️ Using the Application

Once the Streamlit interface is open:

1. Click the audio upload option.
2. Select a meeting recording.
3. Upload a supported audio file.
4. The application sends the recording to the Flask backend.
5. Faster-Whisper transcribes the meeting.
6. Ollama processes the transcript.
7. A meeting summary and key points are generated.
8. The meeting information is stored.
9. The results are displayed in the application.

---

## 🎵 Supported Audio Formats

The application supports common meeting audio formats including:

```text
WAV
MP3
M4A
```

---

# 🔌 API

The Flask backend exposes REST API functionality for communicating with the frontend and processing meetings.

## Health Check

### Endpoint

```text
GET /health
```

### Example

```bash
curl http://127.0.0.1:5000/health
```

### Response

```json
{
  "status": "ok"
}
```

---

# 🗄️ Database

The application uses **SQLite** for storing meeting information.

The database is used to maintain meeting history and associated generated information such as:

* Meeting records
* Transcripts
* Summaries
* Key points

SQLite was selected because it is lightweight and does not require a separate database server for local development.

---

# 🧠 AI Processing

## Speech Recognition

The application uses **Faster-Whisper** to convert meeting audio into text.

```text
Audio
  ↓
Faster-Whisper
  ↓
Transcript
```

---

## Meeting Summarization

The generated transcript is then processed using:

```text
Ollama
   ↓
Llama 3.2
```

The model generates a structured meeting summary and identifies important discussion points.

```text
Transcript
     ↓
Llama 3.2
     ↓
Summary
     +
Key Points
```

---

# 🔐 Local AI Processing

The application uses Ollama to run the language model locally.

This means the project does not require an external cloud-based LLM API key for the summarization component.

---

# 🧪 Testing

The backend can be tested using the health endpoint:

```bash
curl http://127.0.0.1:5000/health
```

Expected:

```json
{
  "status": "ok"
}
```

The complete application can then be tested by uploading a meeting recording through the Streamlit interface.

---

# 🐛 Troubleshooting

## Flask is not starting

Make sure the virtual environment is activated:

```bash
venv\Scripts\activate
```

Then install the dependencies again:

```bash
python -m pip install -r requirements.txt
```

Start Flask:

```bash
python app.py
```

---

## Ollama command is not recognized

Verify Ollama installation:

```bash
ollama --version
```

If Windows cannot find the command, restart the terminal after installing Ollama.

---

## Llama model is missing

Run:

```bash
ollama pull llama3.2:3b
```

Then verify:

```bash
ollama list
```

---

## Streamlit is not starting

Make sure the virtual environment is active:

```bash
venv\Scripts\activate
```

Then run:

```bash
streamlit run frontend.py
```

---

# 📌 Project Status

The project currently provides:

* Audio upload
* Speech transcription
* AI summarization
* Key point extraction
* Meeting storage
* Meeting history
* Flask REST API
* Streamlit interface
* Local LLM processing

---

# 🎥 Demonstration

For a complete demonstration of the project and its functionality:

**[▶️ Watch the Project Demonstration Video](https://drive.google.com/file/d/1BrNhbHtj4TZLrmWWOphivAHi9IFnxEUO/view?usp=sharing)**

---

# 👨‍💻 Project

**Smart Meeting Notes**

An AI-powered solution for automatically converting meeting recordings into useful, structured meeting notes.

---

## 📄 License

This project was developed as part of a project assignment.
