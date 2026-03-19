import streamlit as st
import speech_recognition as sr
import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import tempfile

st.title("🎤 Speech to Text App")

recognizer = sr.Recognizer()
fs = 44100

# 🎯 Recording time control
seconds = st.slider("Recording Time (seconds)", 3, 10, 5)

if st.button("Start Recording"):
    st.write("Recording... Speak now")

    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()

    st.success("Recording complete")

    # 🔥 convert to proper WAV format
    recording = np.int16(recording * 32767)

    temp_wav = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    write(temp_wav.name, fs, recording)

    with sr.AudioFile(temp_wav.name) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)

        st.success(f"Text: {text}")

        # 🔥 Download button
        st.download_button(
            label="Download Text",
            data=text,
            file_name="speech.txt",
            mime="text/plain"
        )

    except:
        st.error("Could not understand audio")