n,m=map(int, input().split())
used=[False]*m

for i in range(n):
    l=int(input())
    x=list(map(int, input().split()))
    for i in range(l):
        if not used[x[i]-1]:
            used[x[i]-1]=True
            print(x[i])
            break
    else:
        print(0)
