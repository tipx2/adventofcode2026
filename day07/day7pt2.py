with open("day07/input7.txt") as f:
  lines = [x.strip().split(" ") for x in f.readlines()]

coords = {}

for line in lines:
  if "is" in line and "at" in line:
    coords[line[0]] = tuple(int(x) for x in line[3].split(","))

def exterp(mid, outer):
    dx,dy = mid[0] - outer[0], mid[1] - outer[1]
    return (mid[0]+dx, mid[0]+dy)

cur_len = 0

while len(coords) != cur_len:
  cur_len = len(coords)
  for line in lines:
    if "between" in line:
        if line[3] in coords and line[5] in coords:
            p1 = coords[line[3]]
            p2 = coords[line[5]]
            coords[line[0]] = ((p1[0] + p2[0])//2, (p1[1] + p2[1])//2)
        elif line[0] in coords and line[3] in coords and line[5] not in coords:
            coords[line[5]] = exterp(coords[line[0]], coords[line[3]])
        elif line[0] in coords and line[5] in coords and line[3] not in coords:
            coords[line[3]] = exterp(coords[line[0]], coords[line[5]])
    elif "from" in line:
        if line[4] in coords and line[0] not in coords:
            dx,dy = line[2].split(",")
            p = coords[line[4]]
            coords[line[0]] = (p[0] + int(dx), p[1] + int(dy))
        elif line[0] in coords and line[4] not in coords:
            dx,dy = line[2].split(",")
            p = coords[line[0]]
            coords[line[4]] = (p[0] - int(dx), p[1] - int(dy))

# print(len(coords))
print(coords["X"])