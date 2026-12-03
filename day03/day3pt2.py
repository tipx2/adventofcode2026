with open("day03/input3.txt") as f:
  lines = [x.strip() for x in f.readlines()]

coords = set()

for i in range(len(lines)):
  for j in range(len(lines[0])):
    if lines[i][j] == "#":
      coords.add((i,j))

cache = set()

for c1 in coords:
  for c2 in coords:
    if c1 == c2:
      continue
    diffx = (c1[0] - c2[0])
    diffy = (c1[1] - c2[1])
    
    c3 = (c1[0] - diffy, c1[1] + diffx)
    c4 = (c2[0] - diffy, c2[1] + diffx)
    
    if c3 not in coords or c4 not in coords:
      continue
    if c3 == c1 or c3 == c2:
      continue
    if c4 == c1 or c4 == c2:
      continue
    if c3 == c4:
      continue
      
    cache.add(tuple(sorted([c1,c2,c3,c4])))

# print(cache)
print(len(cache))