def lz77_compress(data, window_size=20):
    """
    Basic LZ77 compressor returning a list of triples:
    (offset, length, next_char)
    """
    i = 0
    output = []

    while i < len(data):
        match_offset = 0
        match_length = 0
        start = max(0, i - window_size)

        # Search for the longest match in the window
        for j in range(start, i):
            length = 0
            while (i + length < len(data) and 
                   data[j + length] == data[i + length]):
                length += 1

            if length > match_length:
                match_length = length
                match_offset = i - j

        # If match found, emit triple; else literal
        if match_length > 0:
            next_char = data[i + match_length] if i + match_length < len(data) else ""
            output.append((match_offset, match_length, next_char))
            i += match_length + 1
        else:
            output.append((0, 0, data[i]))
            i += 1

    return output


def lz77_decompress(pairs):
    """Decompress LZ77 triples."""
    output = ""

    for offset, length, char in pairs:
        if offset == 0 and length == 0:
            output += char
        else:
            start = len(output) - offset
            for i in range(length):
                output += output[start + i]
            output += char

    return output


# Example
message = "ABABABAABABA"
compressed = lz77_compress(message)
decoded = lz77_decompress(compressed)

print("Compressed:", compressed)
print("Decoded  :", decoded)