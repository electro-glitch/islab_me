from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

data = b"Top Secret Data"
key = b"FEDCBA9876543210FEDCBA98"

iv = get_random_bytes(AES.block_size)

aes_cipher = AES.new(key, AES.MODE_CBC, iv)

padded_data = pad(data, AES.block_size)
ciphertext = aes_cipher.encrypt(padded_data)

print(f'Ciphertext: {ciphertext.hex()}')

aes_decipher = AES.new(key, AES.MODE_CBC, iv)
decrypted_data = unpad(aes_decipher.decrypt(ciphertext), AES.block_size)

print(f'Decrypted Data: {decrypted_data.decode()}')