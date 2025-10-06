import numpy as np

# Hill cipher encryption
def hill_cipher_encrypt(message, key_matrix):
    message = message.replace(" ", "").lower()
    
    if len(message) % 2 != 0:
        message += 'x'
    
    message_numbers = [ord(char) - ord('a') for char in message]
    encrypted_message = ""
    
    for i in range(0, len(message_numbers), 2):
        pair_vector = np.array([[message_numbers[i]], [message_numbers[i+1]]])
        encrypted_vector = np.dot(key_matrix, pair_vector) % 26
        encrypted_message += chr(encrypted_vector[0, 0] + ord('a'))
        encrypted_message += chr(encrypted_vector[1, 0] + ord('a'))
    
    return encrypted_message

# Hill cipher decryption
def hill_cipher_decrypt(ciphertext, key_matrix):
    ciphertext = ciphertext.replace(" ", "").lower()
    ciphertext_numbers = [ord(char) - ord('a') for char in ciphertext]

    # Step 1: determinant of key matrix
    det = int(np.round(np.linalg.det(key_matrix))) % 26
    
    # Step 2: modular inverse of determinant mod 26
    det_inv = mod_inverse(det, 26)
    if det_inv is None:
        raise ValueError("Matrix determinant has no modular inverse, not invertible in mod 26!")

    # Step 3: adjugate (cofactor matrix transpose)
    adjugate = np.round(det * np.linalg.inv(key_matrix)).astype(int) % 26

    # Step 4: decryption matrix
    inv_matrix = (det_inv * adjugate) % 26

    decrypted_message = ""
    for i in range(0, len(ciphertext_numbers), 2):
        pair_vector = np.array([[ciphertext_numbers[i]], [ciphertext_numbers[i+1]]])
        decrypted_vector = np.dot(inv_matrix, pair_vector) % 26
        decrypted_message += chr(decrypted_vector[0, 0] + ord('a'))
        decrypted_message += chr(decrypted_vector[1, 0] + ord('a'))
    
    return decrypted_message

# Modular inverse (Extended Euclidean Algorithm)
def mod_inverse(a, m):
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Example usage
key_matrix = np.array([[3, 3], [2, 7]])
message = "We live in an insecure world"

encrypted_message = hill_cipher_encrypt(message, key_matrix)
print("\nEncrypted Message:", encrypted_message)

decrypted_message = hill_cipher_decrypt(encrypted_message, key_matrix)
print("Decrypted Message:", decrypted_message)
