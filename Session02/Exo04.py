import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd
import time

# --- Load the Sunday.wav file ---
fs, y = wavfile.read(r'C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav')

# Normalize if data is integer type (common for WAV files)
if np.issubdtype(y.dtype, np.integer):
    y = y / np.max(np.abs(y))

# --- Reverse the signal ---
y_reversed = np.flipud(y)

# --- Plot the original and reversed signals ---
plt.figure(figsize=(10, 6))
plt.subplot(2, 1, 1)
plt.plot(y)
plt.title("Original Signal - Sunday.wav")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(y_reversed, color='r')
plt.title("Reversed Signal")
plt.xlabel("Samples")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()

# --- Play both sounds for comparison ---
print("Playing original sound...")
sd.play(y, fs)
time.sleep(len(y) / fs + 1)
sd.stop()

print("Playing reversed sound...")
sd.play(y_reversed, fs)
time.sleep(len(y_reversed) / fs + 1)
sd.stop()
