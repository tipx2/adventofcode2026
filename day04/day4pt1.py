with open("day04/input4.txt") as f:
  lines = [x.strip() for x in f.readlines()]

instructions = 0

for line in lines:
  # go through each possible group number
  for x in range(1,len(line)+1):
    successful = True
    # go through each group that number makes
    for y in range(x):
      # if any group is not contiguous, try the next grouping number
      group = line[y::x].replace("?", "")
      if group == "": # all ?s
        continue
      elif group != len(group) * group[0]: # not all one colour
        successful = False
        break
    if successful:
      instructions += x
      break

print(instructions)