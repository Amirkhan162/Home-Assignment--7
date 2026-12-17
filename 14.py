n = int(input())
data = {}

for _ in range(n):
    line = input().strip()
    parts = line.split(maxsplit=1)
    key = parts[0]
    raw_value = parts[1].strip() if len(parts) > 1 else ""

    if raw_value == "NONE":
        value = None
    else:
        value = raw_value

    data[key] = value

cleaned = {key: value for key, value in data.items() if value is not None and value != ""}

print(data)
print(cleaned)