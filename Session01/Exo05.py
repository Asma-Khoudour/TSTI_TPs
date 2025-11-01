import numpy as np
import matplotlib.pyplot as plt

# Define x and base signals
x = np.arange(-np.pi, np.pi, 0.001)
u = np.sin((np.pi / 4) * x)
v = np.cos((np.pi / 4) * x)

# 1. Addition
Y_add = u + v

# 2. Scaling
alpha = 0.6
beta = 0.4
Y_scaled = alpha*u + beta*v

# 3. Truncation (rectangular window)
window = np.logical_and(x >= -1, x <= 1)
Y_truncated = u * window

# 4. Reversal (signal inversion)
Y_reversed = np.flip(u)

# Plot results
plt.figure(figsize=(10,8))

plt.subplot(4,1,1)
plt.plot(x, Y_add, 'b')
plt.title('Addition: Y(x) = U(x) + V(x)')
plt.xlabel('x'); plt.ylabel('Amplitude'); plt.grid(True)

plt.subplot(4,1,2)
plt.plot(x, Y_scaled, 'r')
plt.title('Scaling: Y(x) = αU(x) + βV(x)')
plt.xlabel('x'); plt.ylabel('Amplitude'); plt.grid(True)

plt.subplot(4,1,3)
plt.plot(x, u, 'k--', label='Original U(x)')
plt.plot(x, Y_truncated, 'g', label='Truncated')
plt.title('Truncation with Π(x)')
plt.xlabel('x'); plt.ylabel('Amplitude')
plt.legend(); plt.grid(True)

plt.subplot(4,1,4)
plt.plot(x, u, 'b--', label='Original')
plt.plot(x, Y_reversed, 'm', label='Reversed')
plt.title('Signal Reversal')
plt.xlabel('x'); plt.ylabel('Amplitude')
plt.legend(); plt.grid(True)

plt.tight_layout()
plt.show()