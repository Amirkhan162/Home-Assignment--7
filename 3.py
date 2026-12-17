text = "mississippi"
freq = {}

for char in text:
    freq[char] = freq.get(char, 0) + 1

most_frequent = max(freq, key=freq.get)
print(most_frequent)