n = int(input())
scores = {}

for _ in range(n):
    subject, score = input().split()
    scores[subject] = int(score)

max_subject = max(scores, key=scores.get)

print(scores)
print(max_subject)