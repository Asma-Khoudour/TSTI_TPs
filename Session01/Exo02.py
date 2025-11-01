import numpy as np
import matplotlib.pyplot as plt

# Define the discrete index vector
n = np.arange(-50, 51)

# Dirac pulse (impulse)
dirac_pulse = (n == 0).astype(int)

# Step signal
step_signal = (n >= 0).astype(int)

# Rectangular window (width = 21 samples)
window_signal = (np.abs(n) <= 10).astype(int)

# Gaussian signal
sigma = 10
gaussian_signal = np.exp(-(n**2) / (2 * sigma**2))

# Plot all signals
plt.figure(figsize=(7,8))

plt.subplot(4,1,1)
plt.stem(n, dirac_pulse)
plt.title('Dirac Pulse')
plt.xlabel('n'); plt.ylabel('Amplitude')

plt.subplot(4,1,2)
plt.stem(n, step_signal)
plt.title('Step Signal')
plt.xlabel('n'); plt.ylabel('Amplitude')

plt.subplot(4,1,3)
plt.stem(n, window_signal)
plt.title('Rectangular Window')
plt.xlabel('n'); plt.ylabel('Amplitude')

plt.subplot(4,1,4)
plt.plot(n, gaussian_signal, linewidth=1.2)
plt.title('Gaussian Signal')
plt.xlabel('n'); plt.ylabel('Amplitude')
plt.grid(True)

plt.tight_layout()
plt.show()
