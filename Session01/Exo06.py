import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# --- Sampling frequency and duration per note ---
Fe = 44100  # Hz
duration = 0.5  # seconds per note
t = np.arange(0, duration, 1 / Fe)

# --- Reference note A4 (440 Hz) ---
F = [440]

# --- Compute the 12 notes of the chromatic scale ---
for n in range(1, 12):
    F.append(F[-1] * 2 ** (1 / 12))

# --- Generate the signal for each note and concatenate ---
melody = np.array([])
for freq in F:
    note = np.sin(2 * np.pi * freq * t)
    melody = np.concatenate((melody, note))

# --- Play the full melody ---
sd.play(melody, Fe)
sd.wait()

# --- Plot the reference note A4 and comparisons ---
plt.figure(figsize=(10, 8))

# 1. Plot A4 (440 Hz) - Full Duration
plt.subplot(3, 1, 1)
plt.plot(t, np.sin(2 * np.pi * 440 * t), 'b')
plt.title("Reference Note A4 (440 Hz) - Full Duration")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

# 2. Zoomed A4 (first 5 ms)
t_zoom = t[t <= 0.005]
plt.subplot(3, 1, 2)
plt.plot(t_zoom, np.sin(2 * np.pi * 440 * t_zoom), 'b')
plt.title("A4 (440 Hz) - Zoomed (First 5 ms)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

# 3. Comparison of all 12 notes (zoomed 5 ms)
plt.subplot(3, 1, 3)
colors = plt.cm.jet(np.linspace(0, 1, len(F)))
for i, freq in enumerate(F):
    plt.plot(t_zoom, np.sin(2 * np.pi * freq * t_zoom),
             color=colors[i], label=f"{freq:.1f} Hz")
plt.title("Comparison of 12 Notes (Zoomed 5 ms)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend(loc="upper right", fontsize='small')
plt.grid(True)

plt.tight_layout()
plt.show()
