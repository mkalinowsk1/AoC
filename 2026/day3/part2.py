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

for (r1, c1), (r2, c2) in itertools.combinations(trees_set, 2):
    dr = r2 - r1
    dc = c2 - c1
    
    if (r1 - dc, c1 + dr) in trees_set and (r2 - dc, c2 + dr) in trees_set:
        ans += 1
        
    if (r1 + dc, c1 - dr) in trees_set and (r2 + dc, c2 - dr) in trees_set:
        ans += 1

print(ans // 4)
