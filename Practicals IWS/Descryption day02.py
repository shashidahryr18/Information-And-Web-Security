word = "Semester5";
word = word.upper() #semester5
#monoalphabetic cipher
fixed = 'TUVWXYZABCDEFGHIJKLMNOPQRS'
normal = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
encrypted=""
for ch in word:
  if ch in normal:
    position = normal.index(ch)
    encrypted+=fixed[position]
  else:
    encrypted+=ch
    print(encrypted)
# decryption
decrypted=""
for ch in encrypted:
  if ch in fixed:
    position = fixed.index(ch)
    decrypted+=normal[position]
  else:
    decrypted+=ch
print(decrypted)

    