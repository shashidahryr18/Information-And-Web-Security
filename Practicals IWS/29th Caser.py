class Caesar:
    def __init__(self, normal_text, shift):
        self.shift = shift
        self.normal_text = normal_text

    def caesar_cipher(self):
        result = ""

        for ch in self.normal_text:
            if ch.isupper():
                result += chr((ord(ch) - ord('A') + self.shift) % 26 + ord('A'))
            elif ch.islower():
                result += chr((ord(ch) - ord('a') + self.shift) % 26 + ord('a'))
            else:
                result += ch

        return result


def decrypt_cipher(cipher_text, shift):
    result = ""

    for ch in cipher_text:
        if ch.isupper():
            result += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
        elif ch.islower():
            result += chr((ord(ch) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += ch

    return result


# Encryption
c = Caesar(normal_text='Exam', shift=2)
encrypted = c.caesar_cipher()

print("Encrypted =", encrypted)

# Decryption
decrypted = decrypt_cipher(encrypted, 2)
print("Decrypted =", decrypted)