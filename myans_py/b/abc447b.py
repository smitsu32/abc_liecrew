from collections import defaultdict

s=list(input())
n=len(s)

d=defaultdict(int)
for i in s:
    d[i]+=1

mx=max(d.values())
l=set()
for k,v in d.items():
    if v==mx:
        l.add(k)

t=''
for i in s:
    if i not in l:
        t+=i

print(t)
