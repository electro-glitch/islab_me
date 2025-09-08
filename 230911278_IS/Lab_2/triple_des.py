from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

data = b"Classified Text"
# Triple DES key must be 24 bytes long
key = b"1234567890ABCDEF12345678"  # 24-byte key for 3DES (192 bits)

iv = get_random_bytes(DES3.block_size)
des3_cipher = DES3.new(key, DES3.MODE_CBC, iv)


padded_data = pad(data, DES3.block_size)
encrypted_data = des3_cipher.encrypt(padded_data)

print(f'Encrypted Data: {encrypted_data.hex()}')

des3_decipher = DES3.new(key, DES3.MODE_CBC, iv)
decrypted_data = unpad(des3_decipher.decrypt(encrypted_data), DES3.block_size)

print(f'Decrypted Data: {decrypted_data.decode()}')