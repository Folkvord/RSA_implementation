import rsa

"""
    This file contains an example use of the implementation.
    - Written by: Kristoffer Folkvord
"""

# Oracle that encrypts and decrypts messages; uses 1024-bit keys
oracle = rsa.rsa(1024)

# Very secret message
msg = "OOGA BOOGA BONG BONG"
print(f"\nMessage: {msg}\n")

encrypted = oracle.encrypt(msg)
print(f"Encrypted message: {encrypted}\n")

decrypted = oracle.decrypt(encrypted)
print(f"Decrypted message: {decrypted}\n")