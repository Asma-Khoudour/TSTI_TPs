import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd

# --- Load the three instrument sounds ---
fs_g, guitar = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav")
fs_b, bass   = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav")
fs_p, percussion = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav")

# --- Check that all have the same sampling frequency ---
if not (fs_g == fs_b == fs_p):
    raise ValueError("Sampling frequencies of the files do not match.")
fs = fs_g

# --- Normalize audio to float in [-1, 1] ---
guitar = guitar.astype(float)/np.max(np.abs(guitar))
bass   = bass.astype(float)/np.max(np.abs(bass))
percussion = percussion.astype(float)/np.max(np.abs(percussion))

# --- Define start and end times for segmentation (seconds) ---
d, f = 10, 20
start, end = int(d*fs), int(f*fs)

# --- Extract segments ---
guitar_seg     = guitar[start:end]
bass_seg       = bass[start:end]
percussion_seg = percussion[start:end]

# --- Verify segment sizes ---
print(f"Guitar segment size: {len(guitar_seg)} samples")
print(f"Bass segment size: {len(bass_seg)} samples")
print(f"Percussion segment size: {len(percussion_seg)} samples")

# --- Perform compositions ---
Comp1 = guitar_seg + bass_seg
Comp2 = guitar_seg + bass_seg + percussion_seg
alpha, beta, delta = 0.7, 0.5, 0.3
Comp3 = alpha*guitar_seg + beta*bass_seg + delta*percussion_seg

# --- Plot compositions ---
plt.figure(figsize=(10, 8))

plt.subplot(3,1,1)
plt.plot(Comp1); plt.title("Composition 1: Guitar + Bass"); plt.ylabel("Amplitude"); plt.grid(True)

plt.subplot(3,1,2)
plt.plot(Comp2); plt.title("Composition 2: Guitar + Bass + Percussion"); plt.ylabel("Amplitude"); plt.grid(True)

plt.subplot(3,1,3)
plt.plot(Comp3); plt.title(f"Composition 3: Weighted Mix ({alpha}, {beta}, {delta})"); plt.xlabel("Samples"); plt.ylabel("Amplitude"); plt.grid(True)

plt.tight_layout()
plt.show()

# --- Play compositions sequentially ---
print("Playing Composition 1...")
sd.play(Comp1, fs); sd.wait()

print("Playing Composition 2...")
sd.play(Comp2, fs); sd.wait()

print("Playing Composition 3...")
sd.play(Comp3, fs); sd.wait()
