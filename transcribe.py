from faster_whisper import WhisperModel

_model = None

def get_model(model_size="base"):
    global _model
    if _model is None:
        _model = WhisperModel(model_size, device="cpu", compute_type="int8")
    return _model

def transcribe_audio(audio_path, model_size="base"):
    model = get_model(model_size)
    segments, _ = model.transcribe(
        audio_path,
        condition_on_previous_text=False,
        vad_filter=True
    )
    return " ".join(segment.text.strip() for segment in segments).strip()
