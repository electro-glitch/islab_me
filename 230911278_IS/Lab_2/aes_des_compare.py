from Crypto.Cipher import DES, AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import time

data = b"Performance Testing of Encryption Algorithms"
key_aes = get_random_bytes(AES.block_size)  # AES key (16 bytes)
key_des = get_random_bytes(DES.block_size)  # DES key (8 bytes)

iv_aes = get_random_bytes(AES.block_size)
iv_des = get_random_bytes(DES.block_size)

# Pad the data
padded_data_aes = pad(data, AES.block_size)
padded_data_des = pad(data, DES.block_size)

# Encrypt using DES
start_des_enc = time.perf_counter()
des_cipher = DES.new(key_des, DES.MODE_CBC, iv_des)
encrypted_des = des_cipher.encrypt(padded_data_des)
end_des_enc = time.perf_counter()

# Encrypt using AES
start_aes_enc = time.perf_counter()
aes_cipher = AES.new(key_aes, AES.MODE_CBC, iv_aes)
encrypted_aes = aes_cipher.encrypt(padded_data_aes)
end_aes_enc = time.perf_counter()

# Decrypt using DES
start_des_dec = time.perf_counter()
des_decipher = DES.new(key_des, DES.MODE_CBC, iv_des)
decrypted_des = unpad(des_decipher.decrypt(encrypted_des), DES.block_size)
end_des_dec = time.perf_counter()

# Decrypt using AES
start_aes_dec = time.perf_counter()
aes_decipher = AES.new(key_aes, AES.MODE_CBC, iv_aes)
decrypted_aes = unpad(aes_decipher.decrypt(encrypted_aes), AES.block_size)
end_aes_dec = time.perf_counter()

# Output
print(f"\nEncrypted Data with standard implementation of DES: {encrypted_des.hex()}")
print(f"Encrypted Data with standard implementation of AES: {encrypted_aes.hex()}")

print(f"\nDecrypted Data with standard implementation of DES: {decrypted_des.decode()}")
print(f"Decrypted Data with standard implementation of AES: {decrypted_aes.decode()}")

# Time results
print("\nPerformance Results:")
print(f"DES Encryption Time: {(end_des_enc - start_des_enc) * 1e6:.2f} µs")
print(f"DES Decryption Time: {(end_des_dec - start_des_dec) * 1e6:.2f} µs")
print(f"AES Encryption Time: {(end_aes_enc - start_aes_enc) * 1e6:.2f} µs")
print(f"AES Decryption Time: {(end_aes_dec - start_aes_dec) * 1e6:.2f} µs")
