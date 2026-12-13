x=int(input())
n=int(input())
w=list(map(int,input().split()))

P=[False]*n

ans=x
for _ in range(int(input())):
    p=int(input())-1
    if P[p]:
        ans-=w[p]
        P[p]=False
    else:
        ans+=w[p]
        P[p]=True

    print(ans)
