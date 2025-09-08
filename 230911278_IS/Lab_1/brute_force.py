from pycipher import Affine
from sympy import mod_inverse

ciphertext = "XPALASXYFGFUKPXUSOGEUTKCDGEXANMGNVS"
# Plaintext "ab" maps to "GL"

p = [0,1]  # 'a'=0, 'b'=1
c = [ord('g') - ord('a'), ord('l') - ord('a')]  # 'g'=6, 'l'=11

b = c[0]
a = (c[1] - b) % 26

# Check gcd for invertibility
from math import gcd
if gcd(a,26) == 1:
    affine_dec = Affine(a, b).decipher(ciphertext)
    print("6 Decrypted affine:", affine_dec)
else:
    print("6 No valid key found")
