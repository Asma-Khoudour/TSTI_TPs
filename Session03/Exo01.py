import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd

# --- Load the three instrument sounds ---
fs_g, guitar = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav")
fs_b, bass = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav")
fs_p, percussion = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav")

# --- Ensure all signals have the same sampling frequency ---
if not (fs_g == fs_b == fs_p):
    raise ValueError("Sampling frequencies of the files do not match!")

fs = fs_g  # use common sampling frequency

# --- Define start and end times (in seconds) ---
d = 10  # start at 10 seconds
f = 20  # end at 20 seconds

# --- Convert to samples ---
start_sample = int(fs * d)
end_sample   = int(fs * f)

# --- Extract 10-second segments from each signal ---
guitar_seg = guitar[start_sample:end_sample]
bass_seg = bass[start_sample:end_sample]
percussion_seg = percussion[start_sample:end_sample]

# --- Check sizes ---
print(f"Guitar segment size: {len(guitar_seg)} samples")
print(f"Bass segment size: {len(bass_seg)} samples")
print(f"Percussion segment size: {len(percussion_seg)} samples")

if len(guitar_seg) == len(bass_seg) == len(percussion_seg):
    print("All three segments have identical sizes")
else:
    print("Segments do not have the same size")

# --- Plot the three segments ---
plt.figure(figsize=(10, 8))

plt.subplot(3,1,1)
plt.plot(guitar_seg)
plt.title('Guitar Segment (10–20 s)')
plt.ylabel('Amplitude')
plt.grid(True)

plt.subplot(3,1,2)
plt.plot(bass_seg)
plt.title('Bass Segment (10–20 s)')
plt.ylabel('Amplitude')
plt.grid(True)

plt.subplot(3,1,3)
plt.plot(percussion_seg)
plt.title('Percussion Segment (10–20 s)')
plt.xlabel('Samples')
plt.ylabel('Amplitude')
plt.grid(True)

plt.tight_layout()
plt.show()

# --- Optional: Play the segments ---
print("Playing Guitar Segment...")
sd.play(guitar_seg, fs)
sd.wait()

print("Playing Bass Segment...")
sd.play(bass_seg, fs)
sd.wait()

print("Playing Percussion Segment...")
sd.play(percussion_seg, fs)
sd.wait()
