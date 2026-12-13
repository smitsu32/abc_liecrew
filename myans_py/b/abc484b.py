k=int(input())
a=list(map(int,input().split()))

f=False
for i in range(k):
    if a[i]==9:
        f=True

if f:
    print(min(a))
else:
    print(-1)
