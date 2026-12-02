with open("input.txt") as fin:
    line = fin.read().strip().split(", ")


def solve():
    dr, dc = -1, 0
    x, y = 0, 0

    visited = {(0, 0)}
    for instruction in line:
        turn, steps = instruction[0], int(instruction[1:])
        if turn == "R":
            dr, dc = dc, -dr
        elif turn == "L":
            dr, dc = -dc, dr
        for i in range(steps):
            x += dr
            y += dc
            if ((x, y)) in visited:
                return abs(x) + abs(y)
            elif ((x, y)) not in visited:
                visited.add((x, y))


manhattan_dist = solve()
print(manhattan_dist)
