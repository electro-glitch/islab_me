from pycipher import Playfair

msg3 = "The key is hidden under the door pad".replace(" ", "").lower()
key3 = "guidance"

playfair_enc = Playfair(key3).encipher(msg3)
print("3 Playfair cipher:", playfair_enc)
