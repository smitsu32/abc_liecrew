n,k=map(int,input().split())
a=list(map(int,input().split()))

now=1
for i in range(n):
    now*=a[i]
    if len(str(now))>k:
        now=1

print(now)
