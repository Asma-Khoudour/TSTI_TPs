import numpy as np
import matplotlib.pyplot as plt

n = 100
x = np.linspace(-np.pi, np.pi, 2000)
f_approx = np.zeros_like(x)
plt.figure()

for k in range(1, n+1):
    if k % 2 == 0:
        b_k = 0
    else:
        b_k = 4/(np.pi*k)
    v = b_k * np.sin(k*x)
    plt.plot(x,v)
    f_approx += v

plt.plot(x, f_approx, 'k', linewidth=2)
plt.title("Fourier Series Approximation of Function 2")
plt.xlabel("t")
plt.ylabel("f(t)")
plt.grid(True)
plt.show()