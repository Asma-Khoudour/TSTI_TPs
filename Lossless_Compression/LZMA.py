import lzma

data = b"Hello Hello Hello Hello!"

# Compress with LZMA
compressed = lzma.compress(data)

# Decompress
decompressed = lzma.decompress(compressed)

print("Compressed:", compressed)
print("Decompressed:", decompressed)