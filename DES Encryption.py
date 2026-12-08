from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b'12345678'

cipher = DES.new(key, DES.MODE_ECB)

plaintext = input("Enter Plain Text: ")

ciphertext = cipher.encrypt(pad(plaintext.encode(), 8))

print("Encrypted Data:", ciphertext.hex())

decrypted = unpad(cipher.decrypt(ciphertext), 8)

print("Decrypted Data:", decrypted.decode())
