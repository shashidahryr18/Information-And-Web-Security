# rail frence cipher
word = 'SEMESTER5' #Transposition
#rails = 2 (no. of rows )
row1=""
row2=""
for ind in range(len(word)):
    if ind % 2 == 0:
        row1 += word[ind]
    else:
        row2 += word[ind]
    rail_fence_cipher = row1 + row2
print(rail_fence_cipher)
