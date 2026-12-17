scores = {}

for _ in range(4):
    name, score = input().split()
    scores[name] = int(score)

print(scores)

for name, score in scores.items():
    status = "Pass" if score >= 60 else "Fail"
    print(f"{name}: {status}")