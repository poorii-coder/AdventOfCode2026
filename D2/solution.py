with open(r"C:\Poorii\AdventOfCode2026\D2\input.txt", "r") as file:
    l = " ".join([line.strip() for line in file.readlines()])

pattern='roygbv'
d={}
for i in pattern:
    d[i]=pattern.index(i)+1
print(d)
start='r'
dist=0

for j in l:
    if j==start:
        dist+=6
    else:
        dist+=(d[j]-d[start]-1)% 6 + 1
    start=j
print(dist)



start='r'
dist=0

counts = {}
#pos = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

counts = {}
for c in l:
    counts[c] = counts.get(c, 0) + 1

current = 'r'
total = 0

while any(counts.values()):
    best_color = None
    best_dist = -1

    for color, count in counts.items():
        if count > 0:
            dist = (d[color] - d[current] - 1) % 6 + 1

            if dist > best_dist:
                best_dist = dist
                best_color = color

    n = counts[best_color]

    total += best_dist + (n - 1) * 6
    counts[best_color] = 0
    current = best_color

print(total)