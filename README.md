# 🎙️ AI Voice Assistant

A Python-based **AI Voice Assistant** that:
- 🎤 Listens for a wake word (**“Hey Assistant”**)  
- 📝 Transcribes speech to text (OpenAI Whisper)  
- 🧠 Responds using GPT (OpenAI API)  
- 🔊 Speaks back using ElevenLabs TTS  

---

## 🚀 Features
- Wake word detection with [Picovoice Porcupine](https://picovoice.ai/platform/porcupine/)
- Speech-to-Text with [Whisper](https://github.com/openai/whisper)
- Conversational memory across turns
- Text-to-Speech with [ElevenLabs](https://elevenlabs.io/)
- Simple Python loop, easy to extend

---


## 🛠️ Installation

Clone the repo and set up a virtual environment:

```powershell
# Windows PowerShell
git clone https://github.com/MuhammadMuzammil21/voice-assistant.git
cd voice-assistant
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

For macOS/Linux, use:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```


## 🔑 API Keys

You’ll need accounts + keys for:

- **OpenAI** → Get API Key
- **ElevenLabs** → Get API Key
- **Picovoice Porcupine** → Get Free Access Key

Add them to your environment variables:

**macOS/Linux:**
```bash
export OPENAI_API_KEY="your-openai-key"
export ELEVENLABS_API_KEY="your-elevenlabs-key"
export PICOVOICE_KEY="your-picovoice-key"
```

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your-openai-key"
$env:ELEVENLABS_API_KEY="your-elevenlabs-key"
$env:PICOVOICE_KEY="your-picovoice-key"
```


## ▶️ Usage

Run the assistant:

```powershell
python assistant.py
```

**Flow:**
- Say “Hey Assistant” to activate
- Speak → your voice is recorded & transcribed
- GPT generates a reply
- ElevenLabs speaks the response aloud
- Say “exit” to quit


## 📂 Project Structure

```
voice-assistant/
│── assistant.py        # Main assistant loop
│── step1_record.py     # Test mic + Whisper
│── step2_gpt.py        # Test GPT connection
│── step3_tts.py        # Test ElevenLabs voice
│── wake_word.py        # Test wake word detection
│── requirements.txt    # Dependencies
│── README.md           # Documentation
│── .gitignore          # Ignore sensitive files

```

## ⚠️ Notes

- Whisper downloads models the first time (can be ~500MB).
- ElevenLabs API usage costs credits → watch your limits.
- Keep API keys out of GitHub and version control.


## 📌 Future Improvements

- Continuous listening (no fixed 5s limit)
- Streaming TTS for faster responses
- Custom ElevenLabs voices
- Persistent memory across sessions


---
