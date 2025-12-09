import numpy as np
import soundfile as sf
from scipy.signal import correlate
from scipy.signal.windows import hamming


def estimate_pitch(signal, fs):
    # Take a segment from the middle of the signal
    segment = signal[len(signal)//4 : len(signal)//4 + fs//2]
    windowed = segment * hamming(len(segment))

    # Autocorrelation
    corr = correlate(windowed, windowed, mode='full')
    corr = corr[len(corr)//2:]  # positive lags only

    # Skip the zero-lag peak and find first major peak
    d = np.diff(corr)
    start = np.where(d > 0)[0][0]
    peak = np.argmax(corr[start:]) + start

    # Convert lag to frequency
    f0 = fs / peak
    return f0

def classify_gender_by_pitch(f0):
    if f0 < 165:   # common threshold
        return "Male"
    else:
        return "Female"

# Load audio
signal, fs = sf.read("sunday-female.wav")

# Convert stereo to mono
if signal.ndim > 1:
    signal = signal.mean(axis=1)

# Estimate pitch
f0 = estimate_pitch(signal, fs)
gender = classify_gender_by_pitch(f0)

print(f"Estimated Fundamental Frequency (F0): {f0:.2f} Hz")
print(f"Predicted Gender: {gender}")
