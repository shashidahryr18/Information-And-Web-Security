import hashlib

text = input("Enter Text: ")

md5_hash = hashlib.md5(text.encode()).hexdigest()
sha256_hash = hashlib.sha256(text.encode()).hexdigest()

print("MD5 Hash     :", md5_hash)
print("SHA-256 Hash :", sha256_hash)
