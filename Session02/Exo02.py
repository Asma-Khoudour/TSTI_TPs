import os
import numpy as np
from scipy.io import wavfile
import soundfile as sf  # To access detailed metadata

# File path
sundayFile = r"C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav"

# Read basic info
fs, y = wavfile.read(sundayFile)

# Read extra info (bit depth, channels)
info = sf.info(sundayFile)

# Display results
print(f"Sampling Frequency (Fe): {fs} Hz")
print(f"Number of Samples: {len(y)}")
print(f"Quantization (Bits per Sample): {info.subtype_info}")
print(f"Duration: {len(y) / fs:.2f} seconds")