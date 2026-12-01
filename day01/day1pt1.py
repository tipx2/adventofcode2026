from collections import Counter

with open("day01/input1.txt") as f:
  lines = [int(x.strip()) for x in f.readlines()]

a = Counter(lines).most_common(3)

print(a[0][0] * a[1][0] * a[2][0])
