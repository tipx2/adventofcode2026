import z3

with open("day11/input11.txt") as f:
  lines = [x.strip() for x in f.readlines()]

solver = z3.Solver()

accs = {i:z3.Int(f"acc{i}") for i in range(len(lines)+1)}

for i,line in enumerate(lines):
  if "if" in line:
    exp,cond = line.split(" if ")
    exp = exp.replace("acc =", "").replace("acc", f"accs[{i}]")
    cond = cond.replace("acc", f"accs[{i}]")
    
    solver.add(accs[i+1] == z3.If(eval(cond), eval(exp), accs[i]))
    
  else:
    line = line.replace("acc", "tmp", 1).replace("acc", f"accs[{i}]").replace("tmp", f"accs[{i+1}]").replace("=", "==")
    solver.add(eval(line))

solver.add(accs[len(lines)] == 2026)

print("got here")

answers = []
while solver.check() == z3.sat:
  m = solver.model()
  ans = m[accs[0]]
  answers.append(ans)
  solver.add(accs[0] != ans)

print(len(answers))