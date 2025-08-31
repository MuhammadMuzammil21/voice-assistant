# wake_word.py
import os
import pvporcupine
import pyaudio
import struct

access_key = os.getenv("PICOVOICE_KEY")
if not access_key:
    raise RuntimeError("⚠️ Please set PICOVOICE_KEY environment variable.")

# Use built-in "Hey Assistant" keyword
porcupine = pvporcupine.create(access_key=access_key, keyword_paths=None, keywords=["hey assistant"])

pa = pyaudio.PyAudio()
audio_stream = pa.open(
    rate=porcupine.sample_rate,
    channels=1,
    format=pyaudio.paInt16,
    input=True,
    frames_per_buffer=porcupine.frame_length
)

print("🎤 Waiting for wake word: 'Hey Assistant'...")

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
