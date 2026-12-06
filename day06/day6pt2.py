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

def try_grid(corner, flipping):
  starting_corner = corner # try corner 0,1,2,3 here to rotate

  coords = {starting_corner: (0,0), mapping[starting_corner][0]: (0,1)}
  cur = mapping[starting_corner][0]

  while True: # construct single edge
    next = [o for o in mapping[cur] if o not in coords and len(mapping[o]) <= 3][0]
    
    coords[next] = (coords[cur][0], coords[cur][1] + 1)
    cur = next
    
    if len(mapping[cur]) == 2:
      break

  while len(coords) != len(mapping): # construct rest of lattice
    addcoords = {}
    for c in coords:
      for option in [o for o in mapping[c] if o not in coords]:
        addcoords[option] = (coords[c][0] - (1 if flipping else -1), coords[c][1]) # try +/- here to flip
    coords.update(addcoords)
  
  return coords[1], coords[2], coords[3], coords[2026]

aim = {1: (47, 30), 2: (29,59), 3: (56,35)}
corners = [x for x in mapping.keys() if len(mapping[x]) == 2]

for c in range(1,4):
  for flip in [True, False]:
    coord1, coord2, coord3, coord2026 = try_grid(corners[c], flip)
    delta1 = (aim[1][0] - coord1[0], aim[1][1] - coord1[1])
    delta2 = (aim[2][0] - coord2[0], aim[2][1] - coord2[1])
    delta3 = (aim[3][0] - coord3[0], aim[3][1] - coord3[1])
    
    if delta1 == delta2 and delta1 == delta3:
      print(f"Coords 2026: {coord2026[0] + delta1[0]},{coord2026[1] + delta1[1]}")

