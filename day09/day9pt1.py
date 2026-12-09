with open("day09/input9.txt") as f:
  lines = [x.strip() for x in f.readlines()]

max_x = len(lines)
max_y = len(lines[0])

costs = {"|": 2, "-":3, "F":5,"7":7, "L":11, "J":13}

total_cost = 0

for i in range(max_x):
  for j in range(max_y):
    letter = lines[i][j]
    
    if letter == ".":
      # if the next tile over is blocked, block off that side. if the next tile over is open, open to that side
      # if they are all ., we can't tell
      
      for delta in [(-1,0), (1,0), (0,-1), (0,1)]:
        pass
    
    total_cost += costs[letter] + 1000 * i + j
      