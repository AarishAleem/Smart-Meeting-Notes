# Smart Meeting Notes

A locally-run meeting assistant that converts recorded meetings into transcripts and structured notes.

## Features

- Audio transcription with faster-whisper
- Local summarization with Ollama
- Decisions, action items, overview and key discussion points
- Flask REST API
- SQLite meeting history
- Streamlit interface
- No paid AI API required

## Architecture

Audio upload → Flask API → faster-whisper → transcript → Ollama → structured summary → SQLite → Streamlit UI

## Requirements

- Python 3.10+
- Ollama
- Ollama model: `llama3.2:3b`

## Setup

### Windows PowerShell

```powershell
python -m venv venv
.env\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
```

### Run

Terminal 1:

```powershell
python app.py
```

Terminal 2:

```powershell
streamlit run frontend.py
```

Open the Streamlit address shown in the terminal.

## API

- `GET /health`
- `POST /api/meetings`
- `GET /api/meetings`
- `GET /api/meetings/<id>`

## Notes

Inference is CPU-oriented and the first run can take longer because Whisper downloads its model. The summarizer uses a local Ollama model.
