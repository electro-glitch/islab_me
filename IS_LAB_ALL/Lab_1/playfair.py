def create_playfair_matrix(key):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    matrix = []
    key = "".join(sorted(set(key), key=key.index))  # preserve order

    for char in key:
        if char not in matrix:
            matrix.append(char)
    
    for char in alphabet:
        if char not in matrix:
            matrix.append(char)
    
    return [matrix[i:i + 5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for i, row in enumerate(matrix):
        if char in row:
            return i, row.index(char)
    return None

def playfair_encipher(pair, matrix):
    r1, c1 = find_position(matrix, pair[0])
    r2, c2 = find_position(matrix, pair[1])

    if r1 == r2:  # same row
        return matrix[r1][(c1 + 1) % 5] + matrix[r2][(c2 + 1) % 5]
    elif c1 == c2:  # same column
        return matrix[(r1 + 1) % 5][c1] + matrix[(r2 + 1) % 5][c2]
    else:  # rectangle
        return matrix[r1][c2] + matrix[r2][c1]

def playfair_decipher(pair, matrix):
    r1, c1 = find_position(matrix, pair[0])
    r2, c2 = find_position(matrix, pair[1])

    if r1 == r2:  # same row → shift left
        return matrix[r1][(c1 - 1) % 5] + matrix[r2][(c2 - 1) % 5]
    elif c1 == c2:  # same column → shift up
        return matrix[(r1 - 1) % 5][c1] + matrix[(r2 - 1) % 5][c2]
    else:  # rectangle
        return matrix[r1][c2] + matrix[r2][c1]

def prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    prepared_text = ""
    i = 0
    while i < len(text):
        prepared_text += text[i]
        if i + 1 < len(text) and text[i] == text[i + 1]:
            prepared_text += 'X'
            i += 1
        else:
            if i + 1 < len(text):
                prepared_text += text[i + 1]
            i += 2
    
    if len(prepared_text) % 2 != 0:
        prepared_text += 'X'
    
    return prepared_text

def playfair_cipher(text, key):
    matrix = create_playfair_matrix(key)
    prepared_text = prepare_text(text)
    ciphertext = ""
    for i in range(0, len(prepared_text), 2):
        ciphertext += playfair_encipher(prepared_text[i:i + 2], matrix)
    return ciphertext

def playfair_decipher_text(ciphertext, key):
    matrix = create_playfair_matrix(key)
    plaintext = ""
    for i in range(0, len(ciphertext), 2):
        plaintext += playfair_decipher(ciphertext[i:i + 2], matrix)
    return plaintext

# Alternative using pycipher library
# from pycipher import Playfair

# msg3 = "The key is hidden under the door pad".replace(" ", "").lower()
# key3 = "guidance"

# playfair_enc = Playfair(key3).encipher(msg3)
# print("3 Playfair cipher:", playfair_enc)
