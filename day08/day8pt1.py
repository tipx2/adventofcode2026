with open("day08/input8.txt") as f:
  lines = [x.strip() for x in f.readlines()]

seed = lines[0].replace("Seed: ", "")
p_start = int(lines[1].replace("Password start: ", ""))
p_length = int(lines[2].replace("Password length: ", ""))

# NAIVE solution

counter = 0
while len(seed) < p_start + p_length:
  seed = seed + seed[counter:counter * 2 + 1][::-1]
  counter += 1


print(seed[p_start-1:p_start+p_length-1])