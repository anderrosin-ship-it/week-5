text = "hello"

# Iga täht eraldi real
for i in text:
    print(i)

# Sõne pikkus ja tähed tagurpidi
length = len(text)
print(length)

for letter in range(len(text) - 1, -1, -1):
    print(text[letter])
