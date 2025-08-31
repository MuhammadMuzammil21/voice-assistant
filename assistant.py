# assistant.py
import os
import struct
import sounddevice as sd
import soundfile as sf
import whisper
from openai import OpenAI
from elevenlabs import generate, play, set_api_key
import pvporcupine
import pyaudio

# ---------------------
# Config & Keys
# ---------------------
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
ELEVEN_KEY = os.getenv("ELEVENLABS_API_KEY")
PICOVOICE_KEY = os.getenv("PICOVOICE_KEY")

if not OPENAI_KEY:
    raise RuntimeError("⚠️ Please set OPENAI_API_KEY env variable.")
if not ELEVEN_KEY:
    raise RuntimeError("⚠️ Please set ELEVENLABS_API_KEY env variable.")
if not PICOVOICE_KEY:
    raise RuntimeError("⚠️ Please set PICOVOICE_KEY env variable.")

client = OpenAI(api_key=OPENAI_KEY)
set_api_key(ELEVEN_KEY)

# ---------------------
# Audio Recording
# ---------------------
SAMPLERATE = 16000
DURATION = 5
FILENAME = "input.wav"

def record_audio(filename=FILENAME, duration=DURATION, samplerate=SAMPLERATE):
    print(f"🎙️ Recording {duration}s...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    sf.write(filename, audio, samplerate)
    print("✅ Recording saved")
    return filename

# ---------------------
# Speech to Text (Whisper)
# ---------------------
whisper_model = whisper.load_model("base")

def speech_to_text(audio_file=FILENAME):
    result = whisper_model.transcribe(audio_file)
    return result["text"].strip()

# ---------------------
# GPT Reply
# ---------------------
conversation = [
    {"role": "system", "content": "You are a helpful, conversational AI voice assistant."}
]

MAX_HISTORY = 10 

def ask_gpt(user_text):
    conversation.append({"role": "user", "content": user_text})

    # Limit memory size
    if len(conversation) > MAX_HISTORY * 2:
        del conversation[1:3]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=conversation
    )
    reply = response.choices[0].message.content.strip()
    conversation.append({"role": "assistant", "content": reply})
    return reply

# ---------------------
# ElevenLabs Speak
# ---------------------
def speak(text):
    audio = generate(
        text=text,
        voice="Rachel",  
        model="eleven_monolingual_v1"
    )
    play(audio)

# ---------------------
# Wake Word Listener
# ---------------------
def wait_for_wake_word():
    print("🎤 Waiting for wake word: 'Hey Assistant'...")

    porcupine = pvporcupine.create(
        access_key=PICOVOICE_KEY,
        keywords=["hey assistant"]
    )

    pa = pyaudio.PyAudio()
    audio_stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=porcupine.frame_length
    )

    try:
        while True:
            pcm = audio_stream.read(porcupine.frame_length, exception_on_overflow=False)
            pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
            result = porcupine.process(pcm)
            if result >= 0:
                print("✅ Wake word detected!")
                break
    finally:
        audio_stream.close()
        pa.terminate()
        porcupine.delete()

# ---------------------
# Main Assistant Loop
# ---------------------
def assistant():
    print("🤖 Voice Assistant ready! Say 'Hey Assistant' to begin.")
    while True:
        wait_for_wake_word()   
        record_audio()         
        user_text = speech_to_text()
        print("🧑 You:", user_text)

        if "exit" in user_text.lower():
            print("👋 Goodbye!")
            break

        reply = ask_gpt(user_text)
        print("🤖 Assistant:", reply)
        speak(reply)

if __name__ == "__main__":
    assistant()
