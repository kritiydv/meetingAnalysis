import whisper
from config import MODEL_SIZE

model = whisper.load_model(MODEL_SIZE)

def transcribe(audio_path):
    result = model.transcribe(audio_path)
    return result["segments"]
