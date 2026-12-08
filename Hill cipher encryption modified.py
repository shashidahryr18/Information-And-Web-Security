key = [[3, 3], [2, 5]]

# Inverse key matrix modulo 26
inverse_key = [[15, 17], [20, 9]]

text = input("Enter Cipher Text: ").upper()

text = text.replace(" ", "")

print("Key Matrix:")
print(key)

print("Inverse Key Matrix:")
print(inverse_key)

print("Cipher Text :", text)

# Decryption logic
plain_text = ""

for i in range(0, len(text), 2):
    x = ord(text[i]) - ord('A')
    y = ord(text[i + 1]) - ord('A')

    p1 = (inverse_key[0][0] * x + inverse_key[0][1] * y) % 26
    p2 = (inverse_key[1][0] * x + inverse_key[1][1] * y) % 26

    plain_text += chr(p1 + ord('A'))
    plain_text += chr(p2 + ord('A'))

print("Plain Text :", plain_text)