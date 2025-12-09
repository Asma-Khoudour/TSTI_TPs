def lzw_compress(data):
    """LZW compression: outputs list of codes."""
    dictionary = {chr(i): i for i in range(256)}
    code = 256
    result = []

    w = ""
    for c in data:
        wc = w + c
        if wc in dictionary:
            w = wc
        else:
            result.append(dictionary[w])
            dictionary[wc] = code
            code += 1
            w = c

    if w:
        result.append(dictionary[w])
    return result


def lzw_decompress(codes):
    """LZW decompression."""
    dictionary = {i: chr(i) for i in range(256)}
    code = 256

    w = dictionary[codes.pop(0)]
    result = w

    for k in codes:
        if k in dictionary:
            entry = dictionary[k]
        else:
            entry = w + w[0]  
        result += entry
        dictionary[code] = w + entry[0]
        code += 1
        w = entry

    return result


# Example
message = "ABABABAABABA"
compressed = lzw_compress(message)
decoded = lzw_decompress(compressed)

print("Compressed:", compressed)
print("Decoded  :", decoded)