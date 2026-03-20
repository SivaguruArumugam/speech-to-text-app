# 🎤 Speech to Text Application

A professional speech recognition system that converts spoken audio into text using Machine Learning and Natural Language Processing techniques.

---

## 🚀 Features

- 🎤 Real-time microphone recording (without PyAudio)
- 📁 Audio file upload support (.wav)
- 🌍 Multi-language support (English, Tamil, Hindi)
- 📝 Accurate speech-to-text conversion
- 📥 Download recognized text as file
- 🔊 Text-to-Speech playback (pyttsx3)
- 💾 Auto-save output to file
- ⚡ Fast and user-friendly UI (Streamlit)

---

## 🛠 Tech Stack

- Python
- Streamlit
- SpeechRecognition
- SoundDevice
- SciPy
- pyttsx3

---

## 📁 Project Structure

speech-to-text-app/
│
├── app.py
├── requirements.txt
├── README.md
│
├── outputs/
│   └── result.txt
│
└── speech-to-text-output.png

---

## ⚙️ Installation

pip install -r requirements.txt

---

## ▶️ Run Application

streamlit run app.py

---

## 🌐 Access

http://localhost:8501

---

## 📸 Output

![Output](speech-to-text-output.png)

---

## 📌 How It Works

1. Record audio using microphone OR upload audio file  
2. Convert audio into text using Google Speech Recognition API  
3. Display recognized text  
4. Allow user to download output  
5. Optional text-to-speech playback  

---

## ⚠️ Notes

- Use `.wav` audio format for best accuracy  
- Microphone requires system permission  
- Internet connection required (Google API)

---

## 🚀 Future Improvements

- Real-time streaming transcription  
- Speaker identification  
- Web deployment (Docker / Cloud)  
- Integration with chatbot  

---

## 👨‍💻 Author

Sivaguru Arumugam

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!