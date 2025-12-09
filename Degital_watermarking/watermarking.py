import numpy as np
from scipy.io import wavfile

# --- Configuration Constants ---
# Watermarking band set to Mid-Frequency (2 kHz to 4 kHz)
MF_START_HZ = 2000
MF_END_HZ = 4000
WATERMARK_STRENGTH = 5000.0

# ========= Generate a fixed secret key =========
def generate_key(length, seed=42):
    """
    Generates a pseudo-random key sequence (Gaussian noise).
    This key is essential for both embedding and detection.
    
    NOTE: The integrity of the key depends entirely on the 'length' being identical 
    in both embedding and detection steps due to the fixed 'seed'.
    """
    rng = np.random.default_rng(seed)
    return rng.standard_normal(length) 

# ========= EMBEDDING =========
def embed_watermark(audio_path, bit, output_path, strength=WATERMARK_STRENGTH):
    """
    Embeds a single bit ('1' or '0') into the Mid-Frequency magnitude spectrum.
    """
    rate, data = wavfile.read(audio_path)
    
    # Handle stereo/mono: use the first channel if stereo
    if data.ndim > 1:
        data = data[:, 0]
    
    # Use float for precision in FFT calculations
    data = data.astype(float)

    N = len(data)
    freq_data = np.fft.fft(data)
    
    # --- Calculate Bin Indices based on Frequency (Hz) ---
    # Bin index k = frequency (f) * N / rate
    mf_start_bin = int(MF_START_HZ * N / rate)
    mf_end_bin = int(MF_END_HZ * N / rate)
    
    # Ensure band is within bounds
    if mf_end_bin >= N // 2:
        mf_end_bin = N // 2 - 1
    
    key_length = mf_end_bin - mf_start_bin
    
    if key_length <= 0:
        print("Error: Audio too short or band too narrow for the selected frequencies.")
        return

    key = generate_key(key_length)
    print(f"[EMBED] Key length: {key_length}") # Diagnostic Print
    
    # Separate Magnitude and Phase (preserving phase is crucial for audio quality)
    magnitude = np.abs(freq_data)
    phase = np.angle(freq_data)
    
    # Determine the direction of embedding
    # Bit 1 = Add key, Bit 0 = Subtract key
    direction = 1 if bit == '1' else -1
    
    # Embed into the positive frequencies magnitude
    magnitude[mf_start_bin:mf_end_bin] += direction * strength * key
    
    # === CRITICAL: Maintain FFT Symmetry for a Real Signal ===
    # We must apply the inverse modification to the negative frequency side (N-k)
    # The key must be reversed for the symmetric half
    magnitude[N-mf_end_bin : N-mf_start_bin] += direction * strength * key[::-1]
    
    # Reconstruct complex signal using modified magnitude and original phase
    new_freq_data = magnitude * np.exp(1j * phase)
    
    # Perform Inverse FFT (IFFT)
    watermarked = np.fft.ifft(new_freq_data).real
    
    # Clip to avoid overflow and cast back to int16 format
    watermarked = np.clip(watermarked, -32768, 32767)
    wavfile.write(output_path, rate, watermarked.astype(np.int16))
    print(f"Watermark bit '{bit}' embedded into MF band ({MF_START_HZ}-{MF_END_HZ} Hz) of: {output_path}")

# ========= DETECTION =========
def detect_watermark(audio_path):
    """
    Detects the watermark bit by correlating the audio's MF magnitude spectrum with the secret key.
    """
    rate, data = wavfile.read(audio_path)
    if data.ndim > 1:
        data = data[:, 0]
    
    data = data.astype(float)
    N = len(data)
    freq_data = np.fft.fft(data)

    # --- Calculate Bin Indices based on Frequency (Hz) ---
    mf_start_bin = int(MF_START_HZ * N / rate)
    mf_end_bin = int(MF_END_HZ * N / rate)
    
    if mf_end_bin >= N // 2:
        mf_end_bin = N // 2 - 1

    key_length = mf_end_bin - mf_start_bin
    
    if key_length <= 0:
        return 'Error'

    key = generate_key(key_length)
    print(f"[DETECT] Key length: {key_length}") # Diagnostic Print
    
    # Check if key length matches embedding (most common failure point)
    # If the lengths are different, the key generated here is totally wrong.

    # Extract magnitude of the specific band
    extracted_magnitude = np.abs(freq_data[mf_start_bin:mf_end_bin])
    
    # Calculate Correlation Coefficient (Pearson R)
    correlation = np.corrcoef(extracted_magnitude, key)[0, 1]

    print(f"Correlation score in MF band: {correlation:.5f}")

    # Thresholding
    if correlation > 0.001: 
        return '1'
    elif correlation < -0.001:
        return '0'
    else:
        return 'None/Unsure'

# =========== TEST ===========
# --- IMPORTANT: Ensure these file paths are correct on your system ---
input_file = r"C:\Users\dell\Documents\M1\TS\souds_Master\sunday.wav" 
output_file = r"C:\Users\dell\Documents\M1\TS\souds_Master\watermarked_sunday.wav"



print("-" * 30)
# Test embedding Bit '1'
embed_watermark(input_file, '1', output_file)
    
# Test detection
result = detect_watermark(output_file)
print("Detected bit:", result)
print("-" * 30)
