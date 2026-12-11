exec("acc = 2026\n" + "".join([(x.strip() + " else acc\n" if "if" in x else x) for x in open("day11/input11.txt").readlines()]) + "print(acc)\n")
