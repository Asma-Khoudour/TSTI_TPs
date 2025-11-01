import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# Sampling frequency
Fe = 44100
# Signal duration in seconds
duration = 1
# Time vector
t = np.arange(0, duration, 1/Fe)

# Frequencies of the signal components
f0, f1, f2 = 400, 500, 1000

# Generate the composite signal
x = np.sin(2 * np.pi * f0 * t) \
  + 0.7 * np.sin(2 * np.pi * f1 * t) \
  + 0.7 * np.sin(2 * np.pi * f2 * t)

# Plot the signal (first 1000 samples)
plt.plot(t[:1000], x[:1000])
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')
plt.title('Complex Audio Signal')
plt.grid(True)
plt.show()

# Play the signal
sd.play(x, Fe)
sd.wait()