# Extremely hardcoded

def perform(input, operation):
  if operation == 0:
      return input * 9
  elif operation == 1:
    s = str(input)
    return 0 if len(s) == 1 else int(s[:-1])
  elif operation == 2:
    s = str(input)
    return int(s.replace("1", "9"))
  elif operation == 3:
    return input * 10 + 9
  elif operation == 4:
    s = str(input)
    return int(s.replace("0", "6"))
  elif operation == 5:
    return input * 8
  elif operation == 6:
    return input * 10 + 2
  elif operation == 7:
    return input // 3
  elif operation == 8:
    return int(oct(input)[2:])

queue = [tuple()]
visited = set()

numbers = set()

while queue:
  node = queue.pop(0)
  
  start = 0
  for op in node:
    start = perform(start, op)
  numbers.add(start)

  for x in range(9):
    new = node + (x,)
    if len(new) <= 3 and new not in visited:
      queue.append(new)
      visited.add(new)

print(sum(numbers))
