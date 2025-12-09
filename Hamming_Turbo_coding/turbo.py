import numpy as np
import sys
sys.stdout.reconfigure(encoding='utf-8')


# -----------------------------
# Utility: safe bits <-> text
# -----------------------------
def read_text_as_bits(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    bits = []
    for ch in text:
        ascii_val = ord(ch) & 0xFF
        bin8 = format(ascii_val, "08b")
        bits.extend(int(b) for b in bin8)
    return np.array(bits, dtype=int), text


def bits_to_text_safe(bits):
    """Convert a bit array to text, preserving length of original text:
       Non-printable bytes are replaced with the Unicode replacement char '�'."""
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) < 8:
            continue
        val = int("".join(str(b) for b in byte), 2)
        if 32 <= val <= 126:  # printable ASCII
            chars.append(chr(val))
        else:
            chars.append("�")
    return "".join(chars)


# --------------
# Encoder (RSC) 
# --------------
def parity(x):
    return bin(x).count("1") % 2

def rsc_step(state, u):
    """Given a 3-bit state (0..7) and input bit u, return (next_state, parity_bit).
       This uses the same update rules you used previously so the trellis matches encoding.
    """
    feedback = u ^ ((state >> 2) & 1)
    next_state = ((state << 1) | feedback) & 0b111
    p = parity(next_state & 0b101)  # parity using generator (octal 5 -> 0b101)
    return next_state, p


class RSCEncoder:
    def __init__(self):
        self.state = 0

    def encode_bit(self, u):
        sys = u
        feedback = u ^ ((self.state >> 2) & 1)
        self.state = ((self.state << 1) | feedback) & 0b111
        p = parity(self.state & 0b101)
        return sys, p

    def reset(self):
        self.state = 0


def turbo_encode(bits, interleaver):
    N = len(bits)
    enc1 = RSCEncoder()
    enc2 = RSCEncoder()

    sys_bits = np.zeros(N, dtype=int)
    p1_bits  = np.zeros(N, dtype=int)
    p2_bits  = np.zeros(N, dtype=int)

    # Encoder 1 (natural order)
    for i in range(N):
        sys_bits[i], p1_bits[i] = enc1.encode_bit(bits[i])

    # Encoder 2 (interleaved)
    inter_bits = bits[interleaver]
    for i in range(N):
        _, p2_bits[i] = enc2.encode_bit(inter_bits[i])

    return sys_bits, p1_bits, p2_bits


# -----------------------------
# Build trellis for decoder
# -----------------------------
def build_trellis():
    """Build transitions for states 0..7 and inputs 0/1:
       next_state[s][u], parity[s][u].
       We derive transitions using the same rsc_step function so encoder/decoder match.
    """
    n_states = 8
    next_state = np.zeros((n_states, 2), dtype=int)
    parity_t = np.zeros((n_states, 2), dtype=int)
    for s in range(n_states):
        for u in (0, 1):
            ns, p = rsc_step(s, u)
            next_state[s, u] = ns
            parity_t[s, u] = p
    return next_state, parity_t


# -----------------------------
# Max-Log-MAP SISO (per frame)
# -----------------------------
def max_log_map(llr_sys, llr_par, a_priori, next_state, parity_t):
    """
    Max-Log-MAP decoder for one constituent code.
    Inputs (arrays of length N):
      - llr_sys: LLRs of systematic bits (shape N)
      - llr_par: LLRs of parity bits (shape N)
      - a_priori: a-priori LLRs on information bits (shape N)
    Returns:
      - LLR_aposteriori: the total LLR for each info bit (shape N)
      - extrinsic: extrinsic LLR to pass to other decoder (shape N), computed as:
            extrinsic = LLR_aposteriori - llr_sys - a_priori
    Notes:
      We operate with n_states = 8 (0..7) derived from encoder implementation.
      We use Max-Log approximation (log-sum ≈ max).
    """
    N = len(llr_sys)
    n_states = next_state.shape[0]
    NEG_INF = -1e9

    # Precompute branch metrics gamma_k(s -> s')
    # For convenience we store for each time k an array gamma_from[s,u]
    # where u is input bit (0/1); gamma corresponds to transition (s -> s')
    gamma = np.zeros((N, n_states, 2))
    for k in range(N):
        for s in range(n_states):
            for u in (0, 1):
                ns = next_state[s, u]
                p = parity_t[s, u]
                # branch metric = 0.5 * [ llr_sys*(1-2*u) + llr_par*(1-2*p) + a_priori*(1-2*u) ]
                # but we incorporate a_priori on systematic bit (we pass llr_sys + a_priori to metric),
                # so implement as:
                gamma[k, s, u] = 0.5 * ( (llr_sys[k] + a_priori[k]) * (1 - 2*u) + llr_par[k] * (1 - 2*p) )

    # Forward recursion (alpha)
    alpha = np.full((N+1, n_states), NEG_INF)
    alpha[0, 0] = 0.0  # assume starting state 0
    for k in range(0, N):
        for s in range(n_states):
            if alpha[k, s] <= NEG_INF/2:
                continue
            for u in (0, 1):
                ns = next_state[s, u]
                val = alpha[k, s] + gamma[k, s, u]
                if val > alpha[k+1, ns]:
                    alpha[k+1, ns] = val

    # Backward recursion (beta)
    beta = np.full((N+1, n_states), NEG_INF)
    beta[N, :] = 0.0  # assume equal end metric (or tail bits not used)
    for k in range(N-1, -1, -1):
        for s in range(n_states):
            for u in (0, 1):
                ns = next_state[s, u]
                val = gamma[k, s, u] + beta[k+1, ns]
                if val > beta[k, s]:
                    beta[k, s] = val

    # Compute aposteriori LLR for each bit:
    LLR_app = np.zeros(N)
    for k in range(N):
        # numerator: max over transitions where u=0 of alpha[k,s] + gamma + beta[k+1,ns]
        # denominator: same but for u=1
        max0 = NEG_INF
        max1 = NEG_INF
        for s in range(n_states):
            for u in (0, 1):
                ns = next_state[s, u]
                metric = alpha[k, s] + gamma[k, s, u] + beta[k+1, ns]
                if u == 0 and metric > max0:
                    max0 = metric
                if u == 1 and metric > max1:
                    max1 = metric
        LLR_app[k] = max0 - max1

    # extrinsic: remove direct systematic and a_priori contributions
    extrinsic = LLR_app - llr_sys - a_priori

    return LLR_app, extrinsic


# -----------------------------
# Turbo decoder (iterative)
# -----------------------------
def turbo_decode_maxlog(llr_sys, llr_p1, llr_p2, interleaver, n_iter=6):
    N = len(llr_sys)
    inv_inter = np.argsort(interleaver)

    next_state, parity_t = build_trellis()

    # initialize a-priori = 0
    a_priori_1 = np.zeros(N)
    a_priori_2 = np.zeros(N)

    # iterative exchange
    for it in range(n_iter):
        # Decoder 1: inputs llr_sys, llr_p1, a_priori_1
        LLR_app1, ext1 = max_log_map(llr_sys, llr_p1, a_priori_1, next_state, parity_t)
        # Interleave extrinsic to feed decoder2
        ext1_inter = ext1[interleaver]

        # Decoder 2: inputs llr_sys(interleaved), llr_p2, a_priori from ext1_inter
        LLR_app2_inter, ext2_inter = max_log_map(llr_sys[interleaver], llr_p2, ext1_inter, next_state, parity_t)

        # Deinterleave extrinsic from decoder2 and use as new a_priori for decoder1
        a_priori_1 = ext2_inter[inv_inter]

        # Optionally: compute a_priori_2 for completeness (not strictly needed)
        a_priori_2 = ext1_inter

    # final LLR estimate (use systematic llr + last a_priori_1)
    final_llr = llr_sys + a_priori_1
    decoded_bits = (final_llr < 0).astype(int)

    return decoded_bits, final_llr


# -----------------------------
# Main simulation
# -----------------------------
if __name__ == "__main__":
    # Read message
    bits, original_text = read_text_as_bits("message.txt")
    N = len(bits)
    if N == 0:
        print("message.txt is empty. Put some text inside and re-run.")
        raise SystemExit()

    print("\n===== ORIGINAL TEXT =====")
    print(original_text)

    # Create interleaver (fixed random pattern)
    rng = np.random.default_rng(12345)  # deterministic seed for repeatability
    interleaver = rng.permutation(N)

    # Encode
    sys_bits, p1_bits, p2_bits = turbo_encode(bits, interleaver)

    # BPSK mapping: 0 -> +1, 1 -> -1
    x_sys = 1 - 2 * sys_bits
    x_p1  = 1 - 2 * p1_bits
    x_p2  = 1 - 2 * p2_bits

    # AWGN channel
    snr_db = 1.0  # you can change this
    noise_std = 1 / np.sqrt(2 * (10**(snr_db / 10)))

    y_sys = x_sys + np.random.normal(0, noise_std, N)
    y_p1  = x_p1  + np.random.normal(0, noise_std, N)
    y_p2  = x_p2  + np.random.normal(0, noise_std, N)

    # LLRs: LLR ≈ 2*y / sigma^2
    llr_sys = 2 * y_sys / (noise_std**2)
    llr_p1  = 2 * y_p1  / (noise_std**2)
    llr_p2  = 2 * y_p2  / (noise_std**2)

    # Build corrupted text from raw systematic LLRs (before decoding)
    raw_bits = (llr_sys < 0).astype(int)
    corrupted_text = bits_to_text_safe(raw_bits)

    print("\n===== RECEIVED TEXT (BEFORE DECODING) =====")
    print(corrupted_text)

    # Decode using Max-Log-MAP turbo decoder
    decoded_bits, final_llr = turbo_decode_maxlog(llr_sys, llr_p1, llr_p2, interleaver, n_iter=6)
    decoded_text = bits_to_text_safe(decoded_bits)

    print("\n===== DECODED TEXT (AFTER ERROR CORRECTION) =====")
    print(decoded_text)

    # Character-level error counts (ensure same length by padding/truncating)
    # Convert original text bytes (ASCII) into same-length characters used by bits_to_text_safe:
    # bits_to_text_safe produces one char per 8 bits, so compute original length in chars
    orig_chars_len = len(original_text)
    # Note: bits_to_text_safe kept length of bytes -> safe compare by characters:
    # Build original_text_bytes to compare char-by-char; if original had non-ASCII >255 we masked earlier,
    # For simplicity, compare by characters up to min length:
    # Use safe conversion of original bits back to chars (same mapping as read_text_as_bits)
    orig_from_bits = bits_to_text_safe(bits)

    # Compare counts
    minlen = min(len(orig_from_bits), len(corrupted_text), len(decoded_text))
    errors_before = sum(1 for i in range(minlen) if orig_from_bits[i] != corrupted_text[i])
    errors_after  = sum(1 for i in range(minlen) if orig_from_bits[i] != decoded_text[i])

    print("\n===== SUMMARY =====")
    print("Characters before decoding errors :", errors_before)
    print("Characters after decoding errors  :", errors_after)
    print("=====================================\n")
