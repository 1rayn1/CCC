import sys

input_data = sys.stdin.read().split()

n = int(input_data[0])

hats = [int(x) for x in input_data[1:n+1]]

half = n // 2
matches = 0

for i in range(half):
    if hats[i] == hats[i + half]:
        matches += 1
        
print(matches * 2)