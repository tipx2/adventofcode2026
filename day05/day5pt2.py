# Extremely hardcoded

def perform(input, operation):
  if operation == -1:
    return input
  elif operation == 0:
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

queue = [(0,-1)]
visited = set()

numbers = set()

while queue:
  node = queue.pop(0)
  
  current_num = node[0]
  current_op = node[1]
  
  current_num = perform(current_num, current_op)
  
  if len(str(current_num)) <= 4:
    numbers.add(current_num)
    for x in range(9):
      new = (current_num, x)
      if new not in visited:
        queue.append(new)
        visited.add(new)

print(sum(numbers))
