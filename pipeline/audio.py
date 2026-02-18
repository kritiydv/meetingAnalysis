import subprocess
import os
from config import AUDIO_PATH

def extract_audio(video_path):
    # ensure folder exists
    os.makedirs(os.path.dirname(AUDIO_PATH), exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",  # overwrite if exists
        "-i", video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        AUDIO_PATH
    ]

    result = subprocess.run(cmd, capture_output=True)

    if not os.path.exists(AUDIO_PATH):
        raise RuntimeError("Audio extraction failed. FFmpeg may not be installed correctly.")

    return AUDIO_PATH
