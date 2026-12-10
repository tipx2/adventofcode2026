with open("day09/input9.txt") as f:
  lines = [x.strip() for x in f.readlines()]

max_x = len(lines)
max_y = len(lines[0])

costs = {"|": 2, "-":3, "F":5,"7":7, "L":11, "J":13}

total_cost = 0

def check_dir(pos, dir):
  x = pos[0] + dir[0]
  y = pos[1] + dir[1]
  if x > max_x-1 or y > max_y-1 or x < 0 or y < 0:
    return "#"
  else:
    return lines[x][y]

left = (0,-1)
right = (0,1)
up = (-1,0)
down = (1,0)

changed = True

while changed:

  changed = False
  for i in range(max_x):
    for j in range(max_y):
      letter = lines[i][j]
      
      if letter == "#":
        continue
      
      if letter == ".":
        
        around = [check_dir((i,j), left), check_dir((i,j), right), check_dir((i,j), up), check_dir((i,j), down)]
        
        openchecks = [around[0] == "L" or around[0] == "F" or around[0] == "-", # left
                  around[1] == "7" or around[1] == "J" or around[1] == "-", # right
                  around[2] == "F" or around[2] == "7" or around[2] == "|", # up
                  around[3] == "L" or around[3] == "J" or around[3] == "|"] # down
        
        closedchecks = [around[0] == "#" or around[0] == "|" or around[0] == "J" or around[0] == "7",
                        around[1] == "#" or around[1] == "|" or around[1] == "F" or around[1] == "L",
                        around[2] == "#" or around[2] == "-" or around[2] == "L" or around[2] == "J",
                        around[3] == "#" or around[3] == "-" or around[3] == "F" or around[3] == "7"]
        
        if openchecks.count(True) == 2:
          
          if openchecks[0] and openchecks[1]:
            letter = "-"
          elif openchecks[0] and openchecks[2]:
            letter = "J"
          elif openchecks[0] and openchecks[3]:
            letter = "7"
          elif openchecks[1] and openchecks[2]:
            letter = "L"
          elif openchecks[1] and openchecks[3]:
            letter = "F"
          elif openchecks[2] and openchecks[3]:
            letter = "|"
          else:
            continue
        
        elif closedchecks.count(False) == 2:
          if not closedchecks[0] and not closedchecks[1]:
            letter = "-"
          elif not closedchecks[0] and not closedchecks[2]:
            letter = "J"
          elif not closedchecks[0] and not closedchecks[3]:
            letter = "7"
          elif not closedchecks[1] and not closedchecks[2]:
            letter = "L"
          elif not closedchecks[1] and not closedchecks[3]:
            letter = "F"
          elif not closedchecks[2] and not closedchecks[2]:
            letter = "|"
          else:
            continue
        
        if letter != ".":
          lines[i] = lines[i][:j] + letter + lines[i][j+1:]
          changed = True


for i in range(max_x):
  for j in range(max_y):
    letter = lines[i][j]
    if letter == "." or letter == "#":
      continue
    total_cost += costs[letter] * ( i + 1000 * j + 1)

print(total_cost)