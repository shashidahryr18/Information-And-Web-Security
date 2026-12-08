key = "MONARCHY"
plaintext = input("Enter Plain Text: ").upper()

print("Keyword :", key)
print("Plain Text :", plaintext)

# Create Playfair Matrix
key = key.replace("J", "I")
letters = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

matrix = []
for char in key + letters:
    if char not in matrix:
        matrix.append(char)

matrix = [matrix[i:i+5] for i in range(0, 25, 5)]

print("\nPlayfair Matrix:")
for row in matrix:
    print(" ".join(row))


# Find position of character
def position(char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j


# Prepare plaintext
plaintext = plaintext.replace("J", "I")
plaintext = "".join(c for c in plaintext if c.isalpha())

pairs = []
i = 0

while i < len(plaintext):
    a = plaintext[i]

    if i + 1 < len(plaintext):
        b = plaintext[i + 1]

        if a == b:
            pairs.append(a + "X")
            i += 1
        else:
            pairs.append(a + b)
            i += 2
    else:
        pairs.append(a + "X")
        i += 1


# Encryption logic
ciphertext = ""

for pair in pairs:
    a, b = pair

    r1, c1 = position(a)
    r2, c2 = position(b)

    # Same row
    if r1 == r2:
        ciphertext += matrix[r1][(c1 + 1) % 5]
        ciphertext += matrix[r2][(c2 + 1) % 5]

    # Same column
    elif c1 == c2:
        ciphertext += matrix[(r1 + 1) % 5][c1]
        ciphertext += matrix[(r2 + 1) % 5][c2]

    # Rectangle rule
    else:
        ciphertext += matrix[r1][c2]
        ciphertext += matrix[r2][c1]


print("Pairs :", " ".join(pairs))
print("Cipher Text :", ciphertext)