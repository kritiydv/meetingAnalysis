import streamlit as st
from pipeline.audio import extract_audio
from pipeline.transcription import transcribe
from pipeline.diarization import diarize
from pipeline.merger import merge_transcript
from pipeline.summarizer import summarize, extract_action_items
from pipeline.translation import translate_to_hindi
from pipeline.insights import talk_time, sentiment_per_speaker

st.title("MeetSage AI – Human in Loop Meeting Intelligence")

video = st.file_uploader("Upload meeting video", type=["mp4"])

if video:
    with open("temp.mp4", "wb") as f:
        f.write(video.read())

    st.info("Extracting audio...")
    audio_path = extract_audio("temp.mp4")

    st.info("Running diarization...")
    diarization = diarize(audio_path)

    st.info("Transcribing...")
    transcript = transcribe(audio_path)

    merged = merge_transcript(diarization, transcript)

    st.subheader("Transcript (Editable)")
    edited_text = ""
    for m in merged:
        line = f"{m['speaker']} [{round(m['start'],2)}]: {m['text']}"
        edited_text += line + "\n"

    edited_text = st.text_area("Review & Edit", edited_text, height=300)

    if st.button("Generate Insights"):
        summary_en = summarize(edited_text)
        summary_hi = translate_to_hindi(summary_en)
        actions = extract_action_items(edited_text)

        st.subheader("Overall Summary (English)")
        st.write(summary_en)

        st.subheader("Overall Summary (Hindi)")
        st.write(summary_hi)

        st.subheader("Action Items")
        for a in actions:
            st.write("- ", a)

        st.subheader("Talk Time")
        st.write(talk_time(merged))

        st.subheader("Sentiment")
        st.write(sentiment_per_speaker(merged))
