m = {c: i for i, c in enumerate("roygbv")}
ans = cur = 0

for c in open("input.txt").readline().strip():
    ans += (m[c] - cur) % 6 or 6
    cur = m[c]

print(ans)

# day 2 part 2
from collections import Counter

result = 0
s = open("input.txt").readline().strip()

counts = Counter(s)
cur = 0
counts["r"] = counts["r"] + 1
for c in "rvbgyo":
    if(counts[c] != 0):
        result += (m[c] - cur) % 6
        result += ((counts[c] - 1)*6)
        cur = m[c]
print(result)