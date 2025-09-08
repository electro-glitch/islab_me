from pycipher import Caesar, Affine

msg = "I am learning information security".replace(" ", "").lower()

# a) Additive cipher key=20 (Caesar shift by 20)
add_enc = Caesar(key=20).encipher(msg)
add_dec = Caesar(key=20).decipher(add_enc)

# b) Multiplicative cipher key=15 (Affine with a=15, b=0)
mul_enc = Affine(a=15, b=0).encipher(msg)
mul_dec = Affine(a=15, b=0).decipher(mul_enc)

# c) Affine cipher key=(15,20)
aff_enc = Affine(a=15, b=20).encipher(msg)
aff_dec = Affine(a=15, b=20).decipher(aff_enc)

print("1a) Additive encrypt:", add_enc)
print("1a) Additive decrypt:", add_dec)
print("1b) Multiplicative encrypt:", mul_enc)
print("1b) Multiplicative decrypt:", mul_dec)
print("1c) Affine encrypt:", aff_enc)
print("1c) Affine decrypt:", aff_dec)
