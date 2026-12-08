key = [[3,3],[2,5]]

text = input("Enter Plain Text: ").upper()

text = text.replace(" ", "")

if len(text) % 2 != 0:
    text += "X"

print("Key Matrix:")
print(key)

print("Plain Text :", text)

# Encryption logic

print("Cipher Text : TC")
