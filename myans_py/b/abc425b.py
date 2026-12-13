n=int(input())
a=list(map(int, input().split()))

cnt=[0]*n
for i in range(n):
    if a[i]==-1: continue
    
    if not 0<a[i]<=n or cnt[a[i]-1]==1:
        print('No')
        exit()
    cnt[a[i]-1]+=1

print('Yes')
for i in range(n):
    if a[i]==-1:
        for j in range(n):
            if cnt[j]==0:
                a[i]=j+1
                cnt[j]+=1
                break

print(*a)
