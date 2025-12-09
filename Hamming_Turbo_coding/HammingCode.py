import random

def calculate_parity_bits(m):
    r = 0
    while (2 ** r) < (m + r + 1):
        r += 1
    return r

def hamming_encode(data_bits):
    m = len(data_bits)
    r = calculate_parity_bits(m)
    n = m + r

    code = ['x'] * (n + 1)
    j = 0
    for i in range(1, n + 1):
        if i & (i - 1) == 0:
            code[i] = 0
        else:
            code[i] = int(data_bits[j])
            j += 1

    for p in range(r):
        pos = 2 ** p
        xor_sum = 0
        for i in range(1, n + 1):
            if i & pos:
                xor_sum ^= code[i]
        code[pos] = xor_sum

    return ''.join(str(bit) for bit in code[1:])

def hamming_decode(received):
    r = 0
    n = len(received)
    while (2 ** r) <= n:
        r += 1

    received = [0] + [int(b) for b in received]
    syndrome = 0
    for p in range(r):
        pos = 2 ** p
        xor_sum = 0
        for i in range(1, n + 1):
            if i & pos:
                xor_sum ^= received[i]
        if xor_sum != 0:
            syndrome += pos

    multiple_errors = False
    if syndrome != 0:
        # Si plus d'une erreur, le code Hamming standard ne peut pas tout corriger
        # Ici, on suppose qu'on a au maximum 1 erreur pour corriger
        received[syndrome] ^= 1

    # Extraction des bits de données
    data_bits = []
    for i in range(1, n + 1):
        if i & (i - 1) != 0:
            data_bits.append(str(received[i]))

    return ''.join(data_bits), syndrome

# -------------------------
# Partie interactive avancée
# -------------------------
data = input("Entrez le mot binaire à transmettre (ex: 1011) : ")
print("Données originales :", data)

encoded = hamming_encode(data)
print("Mot codé Hamming :", encoded)

# Choix du mode d'erreur
mode = input("Voulez-vous insérer une erreur aléatoire ou manuelle ? (a/m) : ").lower()
received = list(encoded)
positions = []

if mode == 'a':
    num_errors = int(input("Combien d'erreurs voulez-vous insérer ? "))
    while len(positions) < num_errors:
        pos = random.randint(0, len(encoded) - 1)
        if pos not in positions:
            received[pos] = '1' if received[pos] == '0' else '0'
            positions.append(pos)
elif mode == 'm':
    positions = list(map(int, input(f"Entrez les positions des erreurs (1-{len(encoded)}), séparées par des espaces : ").split()))
    for pos in positions:
        pos_idx = pos - 1
        received[pos_idx] = '1' if received[pos_idx] == '0' else '0'
else:
    print("Mode invalide, aucune erreur insérée.")

received = ''.join(received)
print("Mot reçu :", received)

decoded, syndrome = hamming_decode(received)
print("Données décodées :", decoded)

if syndrome != 0:
    if len(positions) == 1:
        print(f"Erreur détectée et corrigée à la position : {syndrome}")
    else:
        print(f"Erreur(s) détectée(s). Correction possible uniquement si une seule erreur, syndrome = {syndrome}")
else:
    print("Aucune erreur détectée.")
