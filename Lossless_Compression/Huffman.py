import huffman
from collections import Counter
import math

# 1. Define the message
message = "HELLO, my name is Asma"

# 2. Get unique symbols and their probabilities
counts = Counter(message)
total = len(message)
prob = {symbol: count / total for symbol, count in counts.items()}

print("Original Message:")
print(message)

print("\nUnique Symbols and Probabilities:")
for symbol, p in prob.items():
    print(f"{repr(symbol)} : {p:.3f}")

# 3. Generate Huffman dictionary
prob_list = list(prob.items())
codes = huffman.codebook(prob_list)

print("\nHuffman Dictionary (Symbol | Code):")
for symbol, code in codes.items():
    print(f"{repr(symbol)} : {code}")

# 4. Encode the message
encodedMsg = ''.join([codes[s] for s in message])
print("\nEncoded Bitstream:")
print(encodedMsg)

# 5. Decode the message
rev_codes = {v: k for k, v in codes.items()}
decodedMsg = ""
buffer = ""
for bit in encodedMsg:
    buffer += bit
    if buffer in rev_codes:
        decodedMsg += rev_codes[buffer]
        buffer = ""

print("\nDecoded Message:")
print(decodedMsg)

# 6. Compute average code length
avglen = sum(len(codes[s]) * (counts[s] / total) for s in counts)
print(f"\nAverage code length = {avglen:.3f} bits/symbol")

# 7. Compute entropy
entropy = -sum(p * math.log2(p) for p in prob.values())
print(f"Entropy = {entropy:.3f} bits/symbol")

# 8. Compute efficiency
efficiency = (entropy / avglen) * 100
print(f"Efficiency = {efficiency:.2f} %")

# 9. Compute compression percentage (assuming 8 bits per character)
compression_ratio = 1 - (avglen / 8)
compression_percent = compression_ratio * 100
print(f"Compression Percentage = {compression_percent:.2f} %")

# 10. Verify correctness
if decodedMsg == message:
    print("\nDecoded message matches the original!")
else:
    print("\nDecoded message does NOT match the original.")