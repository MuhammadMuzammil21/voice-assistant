# tts.py
import os
from elevenlabs import generate, play, set_api_key

api_key = os.getenv("ELEVENLABS_API_KEY")
if not api_key:
    raise RuntimeError("⚠️ Please set your ELEVENLABS_API_KEY environment variable.")

set_api_key(api_key)

def speak(text):
    audio = generate(
        text=text,
        voice="Rachel",
        model="eleven_monolingual_v1"
    )
    play(audio)

if __name__ == "__main__":
    speak("Hello, this is your new AI voice assistant speaking!")
