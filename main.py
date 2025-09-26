import rsa

oracle = rsa.rsa(1024)
msg = "OOGA BOOGA BONG BONG"
encrypted = oracle.encrypt(msg)
print(encrypted)
print()
decrypted = oracle.decrypt(encrypted)
print(decrypted)
print()