n=int(input())
p=list(map(int, input().split()))

for i in range(n):
    r=1
    for j in range(n):
        if p[j]>p[i]:
            r+=1
    print(r)
