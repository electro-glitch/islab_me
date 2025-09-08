from pycipher import Vigenere, Autokey

msg2 = "the house is being sold tonight".replace(" ", "").lower()

# Vigenere cipher with key "dollars"
vig_enc = Vigenere("dollars").encipher(msg2)
vig_dec = Vigenere("dollars").decipher(vig_enc)

# Autokey cipher with numeric key=7 → Convert to letter 'h' (0-based)
auto_enc = Autokey('h').encipher(msg2)
auto_dec = Autokey('h').decipher(auto_enc)

print("2 Vigenere encrypt:", vig_enc)
print("2 Vigenere decrypt:", vig_dec)
print("2 Autokey encrypt:", auto_enc)
print("2 Autokey decrypt:", auto_dec)
