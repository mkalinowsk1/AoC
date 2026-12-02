with open("input.txt") as fin:
    lines = fin.read().strip()

pattern = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
ans = 0
current = "r"

letter_counts = {}

for char in lines:
    letter_counts[char] = letter_counts.get(char, 0) + 1
new_input = (
    "r" * letter_counts.get("r", 0)
    + "v" * letter_counts.get("v", 0)
    + "b" * letter_counts.get("b", 0)
    + "g" * letter_counts.get("g", 0)
    + "y" * letter_counts.get("y", 0)
    + "o" * letter_counts.get("o", 0)
)

for char in new_input:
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
