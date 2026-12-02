with open(r"C:\Poorii\AdventOfCode2026\D1\input.txt", "r") as file:
    l = [int(line.strip()) for line in file if line.strip()]
d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
d=dict(sorted(d.items(), key=lambda item: item[1])[:3])
r=1
for j in d:
    r*=j
print(r)
