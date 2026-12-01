from collections import Counter

with open("day01/input1.txt") as f:
  lines = [int(x.strip()) for x in f.readlines()]

a = Counter(lines).most_common()

print(a[-1][0] * a[-2][0] * a[-3][0])
