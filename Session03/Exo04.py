import numpy as np
from scipy.io import wavfile
import sounddevice as sd
import matplotlib.pyplot as plt

# --- Load instrument sounds ---
fs_g, guitar = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav")
fs_b, bass = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav")
fs_p, percussion = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav")

# --- Ensure same sampling frequency ---
assert fs_g == fs_b == fs_p, "Sampling frequencies do not match!"
fs = fs_g

# --- Convert to float and normalize ---
guitar = guitar.astype(float)/np.max(np.abs(guitar))
bass = bass.astype(float)/np.max(np.abs(bass))
percussion = percussion.astype(float)/np.max(np.abs(percussion))

# --- Extract segments (10-20s) ---
d, f = 10, 20
guitar_seg = guitar[int(fs*d):int(fs*f)]
bass_seg   = bass[int(fs*d):int(fs*f)]
percussion_seg = percussion[int(fs*d):int(fs*f)]

# --- Stereo compositions ---
Ster_1 = np.column_stack((guitar_seg, percussion_seg))
Ster_2 = np.column_stack((0.8*guitar_seg, 0.2*percussion_seg))
left_channel  = 0.5*guitar_seg + 0.3*bass_seg
right_channel = 0.2*guitar_seg + 0.7*percussion_seg
Ster_3 = np.column_stack((left_channel, right_channel))

# --- Play stereo sounds ---
print("Playing Ster_1...")
sd.play(Ster_1, fs)
sd.wait()

print("Playing Ster_2...")
sd.play(Ster_2, fs)
sd.wait()

print("Playing Ster_3...")
sd.play(Ster_3, fs)
sd.wait()

# --- Plot left and right channels of Ster_3 ---
t = np.arange(len(left_channel)) / fs
plt.figure(figsize=(10,6))
plt.subplot(2,1,1)
plt.plot(t, left_channel)
plt.title('Stereo 3 - Left Channel')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)

plt.subplot(2,1,2)
plt.plot(t, right_channel)
plt.title('Stereo 3 - Right Channel')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()