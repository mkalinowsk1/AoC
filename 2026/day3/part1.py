import itertools
with open("input.txt") as fin:
	grid = [list(line) for line in fin.read().strip().split("\n")]



trees_set = {
	(i, j)
	for i in range(len(grid))
	for j in range(len(grid[i]))
	if grid[i][j] == "#"
}

ans = 0
max_side = min(len(grid), len(grid[0]))

for r, c in trees_set:

    for d in range(1, max_side):
        if (
            (r + d, c) in trees_set       
            and (r, c + d) in trees_set   
            and (r + d, c + d) in trees_set  
        ):
            ans += 1
print(ans)