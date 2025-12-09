import numpy as np
from scipy.io import wavfile
from scipy.signal.windows import hamming

# -------------------------
# Pre-Emphasis Filter
# -------------------------
def pre_emphasis(signal, coeff=0.97):
    return np.append(signal[0], signal[1:] - coeff * signal[:-1])

# -------------------------
# LPC Coefficients (Autocorrelation + Levinson-Durbin)
# -------------------------
def lpc_coeffs(signal, order):
    # Autocorrelation (only non-negative lags)
    autocorr = np.correlate(signal, signal, mode="full")
    autocorr = autocorr[len(autocorr)//2:]

    if autocorr[0] == 0:
        return None

    R = autocorr[:order + 1]
    a = np.zeros(order + 1)
    e = R[0]

    if e == 0:
        return None

    # Levinson–Durbin recursion
    a[0] = 1.0
    for i in range(1, order + 1):
        acc = R[i]
        for j in range(1, i):
            acc += a[j] * R[i - j]     # note the + sign here
        k = -acc / e

        a_tmp = a.copy()
        for j in range(1, i):
            a[j] = a_tmp[j] + k * a_tmp[i - j]
        a[i] = k
        e *= (1.0 - k * k)

        if e <= 0:
            return None

    return a

# -------------------------
# Formant Extraction
# -------------------------
def get_formants(a, fs):
    if a is None:
        return []

    roots = np.roots(a)
    roots = [r for r in roots if np.imag(r) >= 0]  # upper half-plane

    angs = np.arctan2(np.imag(roots), np.real(roots))
    formants = sorted(angs * (fs / (2 * np.pi)))

    # keep only reasonable formants
    return [f for f in formants if 90 < f < 3500]

# -------------------------
# MAIN PROCESS
# -------------------------
def extract_formants_from_file(file):
    fs, signal = wavfile.read(file)

    # convert to mono
    if signal.ndim > 1:
        signal = signal[:, 0]

    # normalize
    signal = signal.astype(float)
    max_val = np.max(np.abs(signal))
    if max_val == 0:
        return None, None
    signal = signal / max_val

    # pre-emphasis
    signal = pre_emphasis(signal)

    # take 30 ms frame (better if you pick a voiced part manually/with VAD)
    N = int(0.03 * fs)
    if len(signal) < N:
        return None, None
    frame = signal[:N] * hamming(N)

    # Choose LPC order (rule of thumb)
    order = int(2 + 2 * (fs / 1000.0))

    a = lpc_coeffs(frame, order)
    formants = get_formants(a, fs)

    if len(formants) < 2:
        return None, None

    return formants[0], formants[1]  # F1, F2

def predict_gender(F1, F2):
    if F1 is None or F2 is None:
        return "Unknown (Not enough formants detected)"

    # very simple rule-based classification
    if F1 < 500 and F2 < 1500:
        return "Male"
    else:
        return "Female"

# -------------------------
# RUN
# -------------------------
file = "sunday-female.wav"
F1, F2 = extract_formants_from_file(file)

print("\n--- Formant Results ---")
print("F1 =", F1)
print("F2 =", F2)

gender = predict_gender(F1, F2)
print("Predicted Gender:", gender)
