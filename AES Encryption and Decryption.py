from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

key = b'1234567890123456'      # 16-byte key

cipher = AES.new(key, AES.MODE_ECB)

plaintext = input("Enter Plain Text: ")

ciphertext = cipher.encrypt(pad(plaintext.encode(), AES.block_size))

print("Encrypted Data:", ciphertext.hex())

decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

print("Decrypted Data:", decrypted.decode())
