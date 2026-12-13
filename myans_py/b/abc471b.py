from collections import defaultdict

d=defaultdict(int)
for _ in range(int(input())):
    d[input().lower()]+=1
print(max(d.values()))
