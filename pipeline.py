from transcribe import transcribe_audio
from summarize import summarize_transcript

def process_meeting(audio_path):
    print(f"[1/2] Transcribing: {audio_path}")
    transcript = transcribe_audio(audio_path)

    print("[2/2] Creating structured notes...")
    summary = summarize_transcript(transcript)

    return {
        "audio_file": audio_path,
        "transcript": transcript,
        "summary": summary
    }
