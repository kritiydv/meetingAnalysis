# MeetSage AI

AI-powered Human-in-the-Loop Meeting Intelligence System.

## Features

- Speaker-wise transcript with timestamps
- Human speaker mapping
- Editable transcript
- English summary
- Hindi summary
- Action item extraction
- Sentiment per speaker
- Talk-time analytics

## Architecture

Hybrid approach:
- Heavy ML inference (Whisper GPU)
- Lightweight local intelligence UI (Streamlit)

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
