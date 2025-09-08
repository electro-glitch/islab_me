import ecies

message = b"Secure Transactions"

# Generate private key and public key
privkey = ecies.utils.generate_eth_key()
pubkey = privkey.public_key

# Encrypt with public key
ciphertext = ecies.encrypt(pubkey.to_hex(), message)

# Decrypt with private key
plaintext = ecies.decrypt(privkey.to_hex(), ciphertext)

print("Encrypted message:", ciphertext.hex())
print("Decrypted message:", plaintext.decode())
