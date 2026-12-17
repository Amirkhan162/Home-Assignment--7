text = "one plus four plus two"
number_words = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}

total = 0
for word in text.split():
    if word in number_words:
        total += number_words[word]

print(total)