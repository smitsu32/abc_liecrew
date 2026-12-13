n=int(input())
ans=[[] for i in range(n)]

for i in range(n):
    ka=list(map(int,input().split()))
    for j in ka[1:]:
        ans[j-1].append(i+1)

for i in range(n):
    ans[i].sort()
    print(len(ans[i]),*ans[i])
