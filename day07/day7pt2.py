import z3

with open("day07/input7.txt") as f:
  lines = [x.strip().split(" ") for x in f.readlines()]

solver = z3.Optimize()

def z3_creator(point):
  px,py = z3.Int(point + "_x"), z3.Int(point + "_y")
  return px,py

for line in lines:
  if "at" in line:
    p1x,p1y = z3_creator(line[0])
    coords = line[3].split(",")
    
    solver.add_soft(p1x == int(coords[0]))
    solver.add_soft(p1y == int(coords[1]))
    
  elif "between" in line:
    p1x,p1y = z3_creator(line[0])
    p2x,p2y = z3_creator(line[3])
    p3x,p3y = z3_creator(line[5])
    
    solver.add_soft(2 * p1x == (p2x + p3x))
    solver.add_soft(2 * p1y == (p2y + p3y))
    
  elif "from" in line:
    p1x,p1y = z3_creator(line[0])
    p2x,p2y = z3_creator(line[4])
    dx,dy = line[2].split(",")
    
    solver.add_soft(p1x == p2x + int(dx))
    solver.add_soft(p1y == p2y + int(dy))

if solver.check() == z3.sat:
  m = solver.model()
  finalx,finaly = z3_creator("X")

  print(f"{m[finalx]},{m[finaly]}")
  