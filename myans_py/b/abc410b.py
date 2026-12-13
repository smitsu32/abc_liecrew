n,q=map(int, input().split())
x=list(map(int, input().split()))
cnt=[0]*n
ans=[]
for i in range(q):
    if x[i]!=0:
        cnt[x[i]-1]+=1
        ans.append(x[i])
    else:
        mn,idx=10**9,0
        for j in range(n):
            if mn>cnt[j]:
                mn=cnt[j]
                idx=j
        cnt[idx]+=1
        ans.append(idx+1)

print(*ans)
