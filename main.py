import rsa

# Oracle who encrypts and decrypts messages
oracle = rsa.rsa(1024)

msg = "OOGA BOOGA BONG BONG"
print(f"\nMessage: {msg}\n")

encrypted = oracle.encrypt(msg)
print(f"Encrypted message: {encrypted}\n")

decrypted = oracle.decrypt(encrypted)
print(f"Decrypted message: {decrypted}\n")