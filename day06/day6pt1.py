from collections import defaultdict
with open("day06/input6.txt") as f:
  lines = [x.strip() for x in f.readlines()]

mapping = defaultdict(list)

for line in lines:
  start, connectors = line.split("-")
  start = int(start)
  connectors = [int(x) for x in connectors.split(",")]
  
  mapping[start] += connectors
  for con in connectors:
    mapping[con] += [start]

while len(mapping) > 1:
  edges = set(x for x in mapping.keys() if len(mapping[x]) <= 3)
  
  for e in edges:
    del mapping[e]
  
  for e in edges:
    for k in mapping.keys():
      if e in mapping[k]:
        mapping[k].remove(e)

print(list(mapping)[0])