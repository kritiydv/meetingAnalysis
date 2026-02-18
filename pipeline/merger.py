def merge_transcript(diarization, transcript):
    merged = []

    for seg in transcript:
        for d in diarization:
            if d["start"] <= seg["start"] <= d["end"]:
                merged.append({
                    "speaker": d["speaker"],
                    "start": seg["start"],
                    "end": seg["end"],
                    "text": seg["text"]
                })
                break

    return merged
