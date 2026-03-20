import streamlit as st
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import pyttsx3
import os

st.set_page_config(page_title="Speech to Text", layout="centered")

st.title("🎤 Speech to Text App")

os.makedirs("outputs", exist_ok=True)

recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Language selection
language = st.selectbox("🌍 Select Language", ["en-US", "ta-IN", "hi-IN"])

# ---------------- FUNCTION ----------------
def process_audio(file_path):
    with sr.AudioFile(file_path) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language=language)

        st.success("📝 Recognized Text:")
        st.write(text)

        # Save text
        with open("outputs/result.txt", "w", encoding="utf-8") as f:
            f.write(text)

        # Download button
        st.download_button(
            label="📥 Download Text",
            data=text,
            file_name="result.txt",
            mime="text/plain"
        )

        # Text to Speech
        if st.button("🔊 Play Audio"):
            engine.say(text)
            engine.runAndWait()

    except:
        st.error("❌ Could not recognize speech")

# ---------------- MICROPHONE ----------------
st.subheader("🎤 Microphone Input")

duration = st.slider("Recording Duration (seconds)", 1, 10, 5)

if st.button("Start Recording"):
    fs = 44100
    st.info("Recording... Speak now")

    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    write("recorded.wav", fs, recording)

    process_audio("recorded.wav")

# ---------------- FILE UPLOAD ----------------
st.subheader("📁 Upload Audio File")

file = st.file_uploader("Upload .wav file", type=["wav"])

if file:
    with open("temp.wav", "wb") as f:
        f.write(file.read())

    process_audio("temp.wav")