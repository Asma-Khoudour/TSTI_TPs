import numpy as np
import matplotlib.pyplot as plt

# Input signal and impulse response
x = np.array([1, 2, 3, 1])
h = np.array([1, 2, 1, -1])

# Manual convolution
y_manual = np.zeros(len(x) + len(h) - 1)
for n in range(len(y_manual)):
    for k in range(len(x)):
        if 0 <= n-k < len(h):
            y_manual[n] += x[k] * h[n-k]

# Using NumPy built-in convolution
y_conv = np.convolve(x, h)

print("Manual Convolution Result:", y_manual)
print("NumPy Convolution Result:", y_conv)

# Plot for comparison
plt.figure(figsize=(8,4))
plt.stem(range(len(y_conv)), y_conv, linefmt='r-', markerfmt='ro', basefmt='k-', label='NumPy conv')
plt.stem(range(len(y_manual)), y_manual, linefmt='b-', markerfmt='bo', basefmt='k-', label='Manual Convolution')
plt.xlabel('n')
plt.ylabel('Amplitude')
plt.title('Convolution of x(n) and h(n)')
plt.legend()
plt.grid(True)
plt.show()
