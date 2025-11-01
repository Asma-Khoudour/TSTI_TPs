import numpy as np
import matplotlib.pyplot as plt

# Define the discrete vector x
x = np.arange(-np.pi, np.pi, 0.001)

# Define the two functions
u = np.sin((np.pi/4) * x)
v = np.cos((np.pi/4) * x)

# Plot both functions on the same figure
plt.plot(x, u, 'b', label='u(x) = sin(π/4 * x)')
plt.plot(x, v, 'r', label='v(x) = cos(π/4 * x)')
plt.xlabel('x')
plt.ylabel('Amplitude')
plt.title('Representation of u(x) and v(x)')
plt.legend()
plt.grid(True)
plt.show()