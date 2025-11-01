import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import sounddevice as sd

# --- Define each sound file path ---
sundayFile     = r"C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav"
heartFile      = r"C:\Users\dell\Documents\M1\TS\souds_Master\battement.wav"
rainFile       = r"C:\Users\dell\Documents\M1\TS\souds_Master\orage et pluie.wav"
bassFile       = r"C:\Users\dell\Documents\M1\TS\souds_Master\bass.wav"
percussionFile = r"C:\Users\dell\Documents\M1\TS\souds_Master\drums.wav"
guitarFile     = r"C:\Users\dell\Documents\M1\TS\souds_Master\guitar.wav"

# --- Create a list of tuples (variable_name, file_path) ---
files = [
    ("sundayFile", sundayFile),
    ("heartFile", heartFile),
    ("rainFile", rainFile),
    ("bassFile", bassFile),
    ("percussionFile", percussionFile),
    ("guitarFile", guitarFile)
]

# --- Loop through and process each file ---
for var_name, file_path in files:
    # Read the audio file
    fs, y = wavfile.read(file_path)
    
    # Convert to float and normalize if needed
    y = y.astype(float)
    if np.max(np.abs(y)) > 0:
        y = y / np.max(np.abs(y))
    
    # Create time vector
    t = np.arange(len(y)) / fs
    
    # Plot waveform
    plt.figure(figsize=(8, 3))
    plt.plot(t, y)
    plt.title(f"Waveform of {var_name} ({os.path.basename(file_path)})")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    # Play sound
    print(f"Playing: {os.path.basename(file_path)}")
    sd.play(y, fs)
    sd.wait()
