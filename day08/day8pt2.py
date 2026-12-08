with open("day08/input8.txt") as f:
  lines = [x.strip() for x in f.readlines()]

seed = lines[0].replace("Seed: ", "")
p_start = int(lines[1].replace("Password start: ", ""))
p_length = int(lines[2].replace("Password length: ", ""))

p_start += 100000000000000

def get_letter(pos):
  if pos < len(seed):
    return seed[pos]
  else:
    count = len(seed) # start at "added" positions
    
    # find step number this position resides in
    n = 1
    while True:
      if count + n > pos:
        break
      count += n
      n += 1
    
    # find how far into the group this position is
    k = pos - count
    
    # go to the position this letter was copied from
    return get_letter(2 * n - 2 - k)

# 2 * n - 2 - k comes from this (example):
# Step 5:
# abcdeacbedccaed
#     ^^^^^      vvvvv
# abcdeacbedccaedebcae

# for step 5 you go 5 + 5 into the original string ... then take away k which is how far back you are
# that gives you the place where you copied it from
# repeat that backwards through the recursion and you end up at the original string, base case

result = ""
for x in range(p_length):
  result += get_letter(p_start + x-1)

print(result)