from collections import *
a=list(map(int,input().split()))

d=defaultdict(int)
for i in a:
    d[i]+=1

f1,f2=0,0
for i in d:
    if d[i]>=3:
        f1+=1
    if d[i]>=2:
        f2+=1

if f1>=1 and f2>=2:
    print('Yes')
else:
    print('No')
