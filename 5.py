s1, s2 = "listen silent".split()

count1 = {}
for char in s1:
    count1[char] = count1.get(char, 0) + 1

count2 = {}
for char in s2:
    count2[char] = count2.get(char, 0) + 1

if count1 == count2:
    print("Anagram")
else:
    print("Not Anagram")