n,d=map(int,input().split())

t,l=[],[]
for i in range(n):
    ti,li=map(int,input().split())
    t.append(ti)
    l.append(li)

for i in range(d):
    ans=0
    for j in range(n):
        ans=max(ans,(l[j]+i+1)*t[j])
    print(ans)
