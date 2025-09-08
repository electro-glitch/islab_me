import rsa

(public_key, private_key) = rsa.newkeys(2048)

message = b'Asymmetric Decryption'
encrypted_message = rsa.encrypt(message, public_key)

print(f"Encrypted message: {encrypted_message.hex()}")

decrypted_message = rsa.decrypt(encrypted_message, private_key)

print(f"Decrypted message: {decrypted_message.decode()}")