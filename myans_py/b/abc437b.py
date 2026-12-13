h,w,n=map(int,input().split())
a=[set(map(int,input().split())) for i in range(h)]
ans=[0]*h
for i in range(n):
    b=int(input())
    for j in range(h):
        if b in a[j]:
            ans[j]+=1
print(max(ans))
