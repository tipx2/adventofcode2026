import heapq
from math import prod

with open("day10/input10.txt") as f:
  mazes = [maze.split("\n") for maze in f.read().strip("\n").split("\n\n")]

totals = []

for m in mazes:
  walls = set()
  starts = set()
  ends = set()
  
  max_x = len(m)
  max_y = len(m[0])
  
  for i in range(max_x):
    for j in range(max_y):
      if m[i][j] == "#":
        walls.add((i,j))
      elif m[i][j] == "@":
        starts.add((i,j))
      elif m[i][j] == "S":
        ends.add((i,j))
  
  total_cost = 0
  for start in starts:
    visited = {start: 0}
    queue = [(0, start)]
    
    while queue:
      cost, coords = heapq.heappop(queue)
      
      if coords in ends:
        total_cost += cost
        break
      
      for dir in ((1,0), (-1,0), (0,1), (0,-1)):
        new_x = dir[0] + coords[0]
        new_y = dir[1] + coords[1]
        
        if 0 <= new_x < max_x and 0 <= new_y < max_y and (new_x, new_y) not in walls:
          if (new_x, new_y) in visited and visited[(new_x, new_y)] < cost+1:
            continue
          visited[(new_x, new_y)] = cost + 1
          heapq.heappush(queue, (cost + 1, (new_x, new_y)))
          
  totals.append(total_cost)

print(totals)
print(prod(totals))