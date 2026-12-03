with open("day03/input3.txt") as f:
  lines = [x.strip() for x in f.readlines()]

coords = set()

maxy = len(lines)
maxx = len(lines[0])

for i in range(maxy):
  for j in range(maxx):
    if lines[i][j] == "#":
      coords.add((i,j))

squarecount = 0

def new_pos(c, dist):
  newright = (c[0], c[1] + dist)
  newdown = (c[0] + dist, c[1])
  newdiag = (c[0] + dist, c[1]+ dist)
  return newright,newdown,newdiag

for c in coords:
  dist = 1
  newright,newdown,newdiag = new_pos(c, dist)
  while newdiag[0] <= maxy and newdiag[1] <= maxx:
    if newright in coords and newdown in coords and newdiag in coords:
      squarecount += 1
    dist += 1
    newright,newdown,newdiag = new_pos(c, dist)

print(squarecount)
