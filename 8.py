words = "cat dog elephant fox ant".split()
grouped = {}

for word in words:
    length = len(word)
    grouped.setdefault(length, []).append(word)

print(grouped)