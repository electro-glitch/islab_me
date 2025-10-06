from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes
from Crypto.Util.number import getPrime
import time

class SecureCommunicationSystem:
    def __init__(self):
        self.subsystems = {}
        self.logs = []

    def log(self, message):
        self.logs.append(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {message}")
        print(message)

    def create_system(self, subsystem_id):
        # Generate RSA key pair
        rsa_key = RSA.generate(2048)
        private_key = rsa_key
        public_key = rsa_key.publickey()

        # Random private value for DH
        dh_private = int.from_bytes(get_random_bytes(32), 'big')

        self.subsystems[subsystem_id] = {
            'rsa_private': private_key,
            'rsa_public': public_key,
            'dh_private': dh_private,
            'shared_key': None
        }
        self.log(f"{subsystem_id} created with RSA + DH keys.")

    def dh_key_exchange(self, sender_id, receiver_id):
        p = getPrime(2048)
        g = 2

        a = self.subsystems[sender_id]['dh_private']
        b = self.subsystems[receiver_id]['dh_private']

        A = pow(g, a, p)
        B = pow(g, b, p)

        shared_secret_sender = pow(B, a, p)
        shared_secret_receiver = pow(A, b, p)

        if shared_secret_sender == shared_secret_receiver:
            shared_key = shared_secret_sender % (2 ** 128)
            self.subsystems[sender_id]['shared_key'] = shared_key
            self.subsystems[receiver_id]['shared_key'] = shared_key
            self.log(f"Shared key established between {sender_id} and {receiver_id}.")
        else:
            self.log("DH key exchange failed!")

    def encrypt_message(self, sender_id, receiver_id, message):
        if self.subsystems[sender_id]['shared_key'] is None:
            self.log(f"No DH shared key for {sender_id}.")
            return None

        # Use receiver's RSA public key to encrypt
        rsa_public = self.subsystems[receiver_id]['rsa_public']
        cipher_rsa = PKCS1_OAEP.new(rsa_public)
        ciphertext = cipher_rsa.encrypt(message.encode())
        self.log(f"{sender_id} encrypted message for {receiver_id} using RSA.")
        return ciphertext

    def decrypt_message(self, receiver_id, ciphertext):
        if self.subsystems[receiver_id]['shared_key'] is None:
            self.log(f"No DH shared key for {receiver_id}.")
            return None

        rsa_private = self.subsystems[receiver_id]['rsa_private']
        cipher_rsa = PKCS1_OAEP.new(rsa_private)
        try:
            plaintext = cipher_rsa.decrypt(ciphertext).decode()
            self.log(f"Message decrypted for {receiver_id}.")
            return plaintext
        except ValueError:
            self.log("Decryption failed.")
            return None

    def revoke_key(self, subsystem_id):
        if subsystem_id in self.subsystems:
            del self.subsystems[subsystem_id]
            self.log(f"Keys revoked for subsystem {subsystem_id}.")

# Example Usage
secure_system = SecureCommunicationSystem()

secure_system.create_system("Teacher")
secure_system.create_system("Student")
secure_system.create_system("Clerk")

# Establish secure communication using DH
secure_system.dh_key_exchange("Teacher", "Student")
secure_system.dh_key_exchange("Teacher", "Clerk")

# Encrypt a message from Teacher to Student
encrypted_msg = secure_system.encrypt_message("Student", "Teacher", "Errors in marking")
encrypted_msg2 = secure_system.encrypt_message("Teacher", "Clerk", "Updated marks for students")

# Decrypt the message at Student
original_message1 = secure_system.decrypt_message("Teacher", encrypted_msg)
original_message2 = secure_system.decrypt_message("Clerk", encrypted_msg2)
if original_message1:
    print("Decrypted Message from Student to Teacher:", original_message1)
if original_message2:
    print("Decrypted Message from Teacher to Clerk:", original_message2)