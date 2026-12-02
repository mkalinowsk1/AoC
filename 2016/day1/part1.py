with open("example.txt") as fin:
    line = fin.read().strip().split(", ")

dr, dc = -1, 0
x, y = 0, 0

for instruction in line:
    dir, steps = instruction[0], int(instruction[1])
    if dir == "R":
        dr, dc = -dc, dr
    elif dir == "L":
        dr, dc = dc, -dr
    x += dr * steps
    y += dc * steps

manhattan_dist = abs(x) + abs(y)
print(manhattan_dist)
