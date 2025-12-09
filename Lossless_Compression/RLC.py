def rle_encode(data):
    """
    Run-Length Encoding (RLE) compressor.
    Takes a string and returns a list of (symbol, count) pairs.
    """
    if not data:
        return []

    encoded = []   # List to store (symbol, run_length)
    count = 1       # Counter for consecutive characters

    # Loop through the string starting from the second character
    for i in range(1, len(data)):
        # If same as previous character, increase count
        if data[i] == data[i - 1]:
            count += 1
        else:
            # Otherwise, append the previous run and reset count
            encoded.append((data[i - 1], count))
            count = 1

    # Append the last run
    encoded.append((data[-1], count))
    return encoded


def rle_decode(encoded):
    """
    Run-Length Decoding.
    Takes a list of (symbol, count) pairs and reconstructs the original string.
    """
    decoded = ""

    # Repeat each symbol 'count' times
    for symbol, count in encoded:
        decoded += symbol * count

    return decoded


# Example usage:
message = "AAAABBBCCDAA"

# Encode the message using RLE
encoded = rle_encode(message)

# Decode the message back to original
decoded = rle_decode(encoded)

print("Original message:", message)
print("Encoded message :", encoded)
print("Decoded message :", decoded)