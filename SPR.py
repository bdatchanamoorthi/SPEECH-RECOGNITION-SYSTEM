import os
import sounddevice as sd
from scipy.io.wavfile import write

fs = 44100
seconds = 5

# Create folder if it doesn't exist
os.makedirs("audio", exist_ok=True)

print("Recording...")

audio = sd.rec(int(seconds * fs),
               samplerate=fs,
               channels=1,
               dtype='int16')

sd.wait()

write("audio/sample.wav", fs, audio)

print("Audio saved successfully!")