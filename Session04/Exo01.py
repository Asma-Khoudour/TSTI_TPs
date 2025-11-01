import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd

# --- Example array of 10 values ---
x = np.array([1,2,3,4,5,6,7,8,9,10])

# System Y1: average of current and previous sample
Y1 = np.zeros_like(x, dtype=float)
Y1[1:] = 0.5 * (x[1:] + x[:-1])

# System Y2: max of current and previous sample
Y2 = np.zeros_like(x, dtype=float)
Y2[1:] = np.maximum(x[1:], x[:-1])

print("Y1 output for 10-value array:", Y1)
print("Y2 output for 10-value array:", Y2)

# --- Apply systems to a real audio signal ---
fs, y = wavfile.read(r'C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav')
y = y.astype(float)
if np.max(np.abs(y)) > 0:
    y /= np.max(np.abs(y))

# System Y1 on audio
Y1_audio = np.zeros_like(y)
Y1_audio[1:] = 0.5 * (y[1:] + y[:-1])

# System Y2 on audio
Y2_audio = np.zeros_like(y)
Y2_audio[1:] = np.maximum(y[1:], y[:-1])

# --- Zoom parameters ---
zoom_samples = 1000
t = np.arange(len(y)) / fs

# Plot comparison with zoom
t_zoom = t[:zoom_samples]
plt.figure(figsize=(10,6))
plt.subplot(3,1,1); plt.plot(t_zoom, y[:zoom_samples]); plt.title('Original Audio Signal (Zoomed)'); plt.xlabel('Time (s)'); plt.ylabel('Amplitude'); plt.grid(True)
plt.subplot(3,1,2); plt.plot(t_zoom, Y1_audio[:zoom_samples]); plt.title('Output Y1 (Average) - Zoomed'); plt.xlabel('Time (s)'); plt.ylabel('Amplitude'); plt.grid(True)
plt.subplot(3,1,3); plt.plot(t_zoom, Y2_audio[:zoom_samples]); plt.title('Output Y2 (Max) - Zoomed'); plt.xlabel('Time (s)'); plt.ylabel('Amplitude'); plt.grid(True)
plt.tight_layout()
plt.show()


# Listen to processed audio
sd.play(y, fs)
sd.wait()
sd.play(Y1_audio, fs)
sd.wait()
sd.play(Y2_audio, fs)
sd.wait()