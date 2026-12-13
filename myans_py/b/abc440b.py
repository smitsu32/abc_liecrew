n=int(input())
t=list(map(int, input().split()))
st=sorted(t)

ans=[0]*n
for i in range(n):
    for j in range(n):
        if t[i]==st[j]:
            ans[j]=i+1

print(*ans[:3])
