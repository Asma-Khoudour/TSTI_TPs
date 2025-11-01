import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd
from scipy.signal import resample_poly

# --- Read the original sound ---
file_path = r"C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav"
fs, y = wavfile.read(file_path)

# Convert to float for processing
y = y.astype(float)
if np.max(np.abs(y)) > 0:
    y = y / np.max(np.abs(y))  # Normalize

# Convert stereo to mono if needed
if y.ndim > 1:
    y = y[:, 0]

# --- Play original sound ---
print("Playing original sound...")
sd.play(y, fs)
sd.wait()

# --- Downsampling ---
N = 2  # Downsample factor
y_down = y[::N]  # Simple decimation
fs_down = fs // N

print("Playing downsampled sound...")
sd.play(y_down, fs_down)
sd.wait()

# --- Upsampling (from the downsampled signal) ---
# Insert zeros between samples
y_up = np.zeros(len(y_down) * N)
y_up[::N] = y_down
fs_up = fs  # Back to original sampling rate

print("Playing upsampled sound (zero-inserted)...")
sd.play(y_up, fs_up)
sd.wait()

# --- Display results ---
print("\n--- Sampling Info ---")
print(f"Original Sampling Frequency: {fs} Hz")
print(f"Downsampled Sampling Frequency: {fs_down} Hz")
print(f"Upsampled Sampling Frequency: {fs_up} Hz")
print(f"Original Length: {len(y)} samples")
print(f"Downsampled Length: {len(y_down)} samples")
print(f"Upsampled Length: {len(y_up)} samples")

# --- Plot comparison ---
t_orig = np.arange(len(y)) / fs
t_down = np.arange(len(y_down)) / fs_down
t_up = np.arange(len(y_up)) / fs_up

plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t_orig[:500], y[:500], 'b')
plt.title("Original Signal (Zoomed View)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t_down[:250], y_down[:250], 'r')
plt.title("Downsampled Signal (Fewer Samples)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.stem(t_up[:500], y_up[:500], linefmt='k-', markerfmt=' ', basefmt=' ')
plt.title("Upsampled Signal (Zeros Inserted)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()
