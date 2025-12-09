import numpy as np
import matplotlib.pyplot as plt

n = 100
x = np.linspace(0, np.pi, 2000)
f_approx = np.zeros_like(x)
plt.figure()

for k in range(1, n+1):
    if k % 2 == 0:
        a_k = 0
    else:
        a_k = -2/(np.pi * k**2)
    b_k = (-1)**(k+1)/k
    v = a_k*np.cos(k*x) + b_k*np.sin(k*x)
    plt.plot(x,v)
    f_approx += v

a0 = np.pi / 4
f_approx += a0
plt.plot(x, f_approx, 'k', linewidth=2)
plt.title("Fourier Series Approximation of Function 4")
plt.xlabel("t")
plt.ylabel("f(t)")
plt.grid(True)
plt.show()