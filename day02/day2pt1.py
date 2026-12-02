with open("day02/input2.txt") as f:
  program = f.read().strip()

distance = 0
prev_letter = "r"

mapping = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v":5}

for letter in program:
  if mapping[letter] <= mapping[prev_letter]:
    distance += 6 - mapping[prev_letter] + mapping[letter]
  else:
    distance += mapping[letter] - mapping[prev_letter]
  
  prev_letter = letter

print(distance)
