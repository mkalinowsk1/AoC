import re
with open("input.txt") as fin:
	lines = fin.read().strip().split("\n")



ans = 0

def chunks(l, n):
	for i in range(0, n):
		yield l[i::n]


def find_shortest_pattern(s):
	N = len(s)
	for i in range(1, N + 1):
		if all(not check_for_collisions(l) for l in chunks(s, i)):
			return i
		

def check_for_collisions(l):
	known = [c for c in l if c != "?"]
	return len(set(known)) > 1

new_input = ""
for line in lines:
	new_input += line

ans += find_shortest_pattern(new_input)

print(ans)
