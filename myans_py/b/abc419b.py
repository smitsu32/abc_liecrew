from collections import defaultdict
d=defaultdict(int)

for _ in range(int(input())):
    q=input().split()
    if q[0]=='1':
        x=int(q[1])
        d[x]+=1
    else:
        m=min(d.keys())
        d[m]-=1
        if d[m]==0:
            del d[m]
        print(m)
