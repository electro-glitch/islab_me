from Crypto.Random import random
from Crypto.Util.number import bytes_to_long, long_to_bytes

# Given public key (p, g, h) and message m (int), encrypt as:

def elgamal_encrypt(p, g, h, m):
    k = random.StrongRandom().randint(1, int(p)-2)
    c1 = pow(g, k, p)
    c2 = (m * pow(h, k, p)) % p
    return (c1, c2)

def elgamal_decrypt(p, x, c1, c2):
    s = pow(c1, x, p)
    s_inv = pow(s, -1, p)  # Modular inverse in Python 3.8+
    m = (c2 * s_inv) % p
    return m

# Generate keys
from Crypto.PublicKey import ElGamal
from Crypto.Random import get_random_bytes

key = ElGamal.generate(384, get_random_bytes)
p, g, x = key.p, key.g, key.x
h = pow(g, x, p)

message = "Confidential Data"
msg_int = bytes_to_long(message.encode())

ciphertext = elgamal_encrypt(p, g, h, msg_int)
print("Ciphertext:", ciphertext)

decrypted_int = elgamal_decrypt(p, x, *ciphertext)
decrypted_msg = long_to_bytes(decrypted_int).decode()

print("Decrypted message:", decrypted_msg)
