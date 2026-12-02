with open("input.txt") as fin:
    lines = fin.read().strip()

pattern = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
ans = 0
current = "r"


for char in lines:
    if pattern[current] < pattern[char]:
        ans += pattern[char] - pattern[current]
        current = char
    elif pattern[current] > pattern[char]:
        ans += 6 + pattern[char] - pattern[current]
        current = char
    elif pattern[current] == pattern[char]:
        ans += 6
        current = char

print(ans)
