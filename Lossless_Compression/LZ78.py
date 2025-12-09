def lz78_compress(data):
    """LZ78 compression returning list of (index, symbol)."""
    dictionary = {"" : 0}
    word = ""
    result = []
    dict_size = 1

    for c in data:
        if word + c in dictionary:
            word += c
        else:
            result.append((dictionary[word], c))
            dictionary[word + c] = dict_size
            dict_size += 1
            word = ""

    if word:
        result.append((dictionary[word], ""))

    return result


def lz78_decompress(pairs):
    """LZ78 decompression."""
    dictionary = {0: ""}
    result = ""
    dict_size = 1

    for index, symbol in pairs:
        entry = dictionary[index] + symbol
        result += entry
        dictionary[dict_size] = entry
        dict_size += 1

    return result

message = "ABABABAABABA"
compressed = lz78_compress(message)
decoded = lz78_decompress(compressed)

print("Compressed:", compressed)
print("Decoded  :", decoded)