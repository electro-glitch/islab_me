def find_shift_key(ct, pt):
    return (ord(ct[0].lower()) - ord(pt[0].lower())) % 26

def caesar_decrypt(text, key):
    return ''.join(chr((ord(c.lower()) - ord('a') - key) % 26 + ord('a')) for c in text)

ct1 = "CIW"
pt1 = "yes"
key = find_shift_key(ct1, pt1)

ct2 = "XVIEWYWI"
print("5 Shift cipher key:", key)
print("5 Decrypted message:", caesar_decrypt(ct2, key))
print("Attack type: Known plaintext attack")
