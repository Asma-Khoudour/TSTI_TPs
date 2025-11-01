import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# --- Load signals ---
fs1, x1 = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav")
fs2, x2 = wavfile.read(r"C:\Users\dell\Documents\M1\TS\souds_Master\battement.wav")

# Normalize
x1 = x1.astype(float) / np.max(np.abs(x1))
x2 = x2.astype(float) / np.max(np.abs(x2))

# Truncate to same length
min_len = min(len(x1), len(x2))
x1 = x1[:min_len]
x2 = x2[:min_len]

# Auto-correlation
autocorr_x1 = np.correlate(x1, x1, mode='full') / np.max(np.abs(np.correlate(x1, x1, mode='full')))
lags1 = np.arange(-min_len+1, min_len)
plt.figure()
plt.plot(lags1, autocorr_x1)
plt.title('Auto-correlation of Sunday.wav')
plt.xlabel('Lag')
plt.ylabel('Normalized correlation')
plt.grid(True)
plt.show()

# Cross-correlation
crosscorr_x1x2 = np.correlate(x1, x2, mode='full') / np.max(np.abs(np.correlate(x1, x2, mode='full')))
lags2 = np.arange(-min_len+1, min_len)
plt.figure()
plt.plot(lags2, crosscorr_x1x2)
plt.title('Cross-correlation: Sunday.wav vs Heartbeat.wav')
plt.xlabel('Lag')
plt.ylabel('Normalized correlation')
plt.grid(True)
plt.show()