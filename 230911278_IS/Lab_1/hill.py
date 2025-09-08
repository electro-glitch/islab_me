from pycipher import Hill

msg4 = "We live in an insecure world".replace(" ", "").lower()
key4 = [[3,3],[2,7]]

hill_enc = Hill(key4).encipher(msg4)
print("4 Hill cipher:", hill_enc)
