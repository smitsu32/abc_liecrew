n,m=map(int, input().split())
h=list(map(int, input().split()))

now=m
for i in range(n):
    if now-h[i]<0:
        print(i)
        exit()
    now-=h[i]
print(n)
