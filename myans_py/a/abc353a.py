n=int(input())
h=list(map(int, input().split()))

now=h[0]
idx=-1
for i in range(1,n):
    if now<h[i]:
        now=h[i]
        print(i+1)
        exit()
print(-1)
