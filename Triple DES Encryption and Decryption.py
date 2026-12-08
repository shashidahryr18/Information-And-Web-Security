from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad

key = DES3.adjust_key_parity(b'123456789012345678901234')

cipher = DES3.new(key, DES3.MODE_ECB)

plaintext = input("Enter Plain Text: ")

ciphertext = cipher.encrypt(pad(plaintext.encode(), 8))

print("Encrypted Data:", ciphertext.hex())

decrypted = unpad(cipher.decrypt(ciphertext), 8)

print("Decrypted Data:", decrypted.decode())
