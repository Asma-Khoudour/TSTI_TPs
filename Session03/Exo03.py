import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd

# --- Load instrument sounds ---
fs_g, guitar = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav")
fs_b, bass = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav")
fs_p, percussion = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav")

# --- Ensure all are same sampling frequency ---
assert fs_g == fs_b == fs_p, "Sampling frequencies do not match!"
fs = fs_g

# --- Convert to float and normalize ---
guitar = guitar.astype(float)/np.max(np.abs(guitar))
bass = bass.astype(float)/np.max(np.abs(bass))
percussion = percussion.astype(float)/np.max(np.abs(percussion))

# --- Extract 10-second segments ---
d, f = 10, 20
guitar_seg = guitar[int(fs*d):int(fs*f)]
bass_seg = bass[int(fs*d):int(fs*f)]
percussion_seg = percussion[int(fs*d):int(fs*f)]

# --- Create ramp and apply to guitar ---
L = len(guitar_seg)
ramp = np.linspace(0, 1, L)
guitar_ramped = guitar_seg * ramp

# --- Plot ramped guitar ---
plt.figure(figsize=(8,3))
plt.plot(guitar_ramped)
plt.title('Guitar Segment Multiplied by Ramp')
plt.xlabel('Samples')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()

# --- Play ramped guitar ---
print("Playing ramped guitar segment...")
sd.play(guitar_ramped, fs)
sd.wait()

# --- Merge ramped guitar with bass and percussion ---
merged = guitar_ramped + bass_seg + percussion_seg

# --- Play merged sound ---
print("Playing merged sound (ramped guitar + bass + percussion)...")
sd.play(merged, fs)
sd.wait()