from pycipher import ColTrans, Railfence

text = "HELLO WORLD"
key = "31452"   # permutation key (as string or list of numbers)

enc = ColTrans(key).encipher(text)
dec = ColTrans(key).decipher(enc)

print("Columnar Enc:", enc)
print("Columnar Dec:", dec)

# Rail Fence Cipher
rail_enc = Railfence(3).encipher(text)
rail_dec = Railfence(3).decipher(rail_enc)

print("Rail Fence Enc:", rail_enc)
print("Rail Fence Dec:", rail_dec)
