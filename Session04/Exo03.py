import numpy as np
import matplotlib.pyplot as plt

# Define sequences
x1 = np.array([1, -2, 1])
x2 = np.concatenate((np.ones(6), [0]))

# Convolution
y_conv = np.convolve(x1, x2)

# Plot convolution
plt.figure(figsize=(8,3))
plt.stem(range(len(y_conv)), y_conv, linefmt='b-', markerfmt='bo', basefmt='k-')
plt.title('Convolution Result: x1(n) * x2(n)')
plt.xlabel('n')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()