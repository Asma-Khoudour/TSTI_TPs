import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# Sampling frequency
Fe = 44100
duration = 2 
t = np.arange(0, duration, 1/Fe)

# Define signals
u = np.sin((np.pi / 4) * 400 * t)
v = np.cos((np.pi / 4) * 400 * t)

# Add random noise
noise_amplitude = 0.3
noise = noise_amplitude * np.random.randn(len(t))
u_noisy = u + noise
v_noisy = v + noise

# Normalize signals to range [-1, 1]
def normalize(signal):
    return signal / np.max(np.abs(signal))

# Plot original and noisy signals
plt.figure(figsize=(10,6))
plt.subplot(2,1,1)
plt.plot(t[:2000], u_noisy[:2000], 'r--', label='Noisy u(x)')
plt.plot(t[:2000], u[:2000], 'b', label='Original u(x)')
plt.title('Signal u(x) with Added Noise')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

plt.subplot(2,1,2)
plt.plot(t[:2000], v_noisy[:2000], 'm--', label='Noisy v(x)')
plt.plot(t[:2000], v[:2000], 'g', label='Original v(x)')
plt.title('Signal v(x) with Added Noise')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Play sounds
print("Playing original u(x)...")
sd.play(normalize(u), Fe)
sd.wait()

print("Playing noisy u(x)...")
sd.play(normalize(u_noisy), Fe)
sd.wait()

print("Playing original v(x)...")
sd.play(normalize(v), Fe)
sd.wait()

print("Playing noisy v(x)...")
sd.play(normalize(v_noisy), Fe)
sd.wait()
