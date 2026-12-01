with open("input.txt") as fin:
	lines = fin.read().strip().split("\n")

counter = {}
ans = 1

for line in lines:
	counter[line] = counter.get(line, 0) + 1

sorted_counter = list(dict(sorted(counter.items(),key=lambda item: item[1], reverse=True)))
for val in sorted_counter[:3]:
	ans *= int(val)

print(ans)