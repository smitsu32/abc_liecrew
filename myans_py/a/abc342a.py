from collections import defaultdict

s=input()
d=defaultdict(int)
for i in range(len(s)):
    d[s[i]]+=1

for i in d:
    if d[i]==1:
        u=i

for i in range(len(s)):
    if s[i]==u:
        print(i+1)
        exit()
