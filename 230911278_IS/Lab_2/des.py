from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

plaintext = b"Confidential Data"
key = b"A1B2C3D4"

des_cipher = DES.new(key, DES.MODE_CBC)

padded_data = pad(plaintext, DES.block_size)
ciphertext = des_cipher.encrypt(padded_data)

print(f"Ciphertext: {ciphertext.hex()}")

des_decipher = DES.new(key,DES.MODE_CBC,iv=des_cipher.iv)
decrypted_data = unpad(des_decipher.decrypt(ciphertext), DES.block_size)

print(f'Decrypted Data: {decrypted_data.decode()}')