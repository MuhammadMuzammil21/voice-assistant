# record.py
import sounddevice as sd
import soundfile as sf
import whisper

SAMPLERATE = 16000
DURATION = 5  # seconds
FILENAME = "input.wav"

def record(filename=FILENAME, duration=DURATION, samplerate=SAMPLERATE):
    print(f"🎙️  Recording {duration}s (samplerate={samplerate})...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1)
    sd.wait()
    sf.write(filename, audio, samplerate)
    print(f"✅ Saved {filename}")
    return filename

if __name__ == "__main__":
    filename = record()
    print("⏳ Loading Whisper model (may take a bit the first time)...")
    model = whisper.load_model("base")
    result = model.transcribe(filename)
    print("\n--- TRANSCRIPTION ---")
    print(result.get("text", "").strip())
    print("---------------------")