class caesar:
    def __init__(self, normal_text, shift):
        self.s = shift
        self.normal = normal_text

    def caesar_cipher(self):
        result = ''

        for ch in self.normal:
            if ch.isupper():
                result += chr((ord(ch) - ord('A') + self.s) % 26 + ord('A'))
            elif ch.islower():
                result += chr((ord(ch) - ord('a') + self.s) % 26 + ord('a'))
            else:
                result += ch

        return result


text = input("Enter the text: ")
shift = int(input("Enter the shift: "))

obj = caesar(text, shift)

print("Encrypted text:", obj.caesar_cipher())