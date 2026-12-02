from collections import Counter
with open("day02/input2.txt") as f:
  program = f.read().strip()

c = Counter(program)
order = "roygbv"
mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v":5}

distance = 0
curr_letter = "r"

for i in range(len(program)):
  test_letter = curr_letter
  while c[test_letter] == 0:
    test_letter = order[(mapping[test_letter]-1) % len(order)]
  
  c[test_letter] -= 1
  
  if mapping[test_letter] <= mapping[curr_letter]:
    distance += 6 - mapping[curr_letter] + mapping[test_letter]
  else:
    distance += mapping[test_letter] - mapping[curr_letter]
  
  curr_letter = test_letter
    

print(distance)
