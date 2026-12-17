text = "aabbcddee"
freq = {}

for char in text:
    freq[char] = freq.get(char, 0) + 1

first_unique = None
for char in text:
    if freq[char] == 1:
        first_unique = char
        break

print(first_unique)