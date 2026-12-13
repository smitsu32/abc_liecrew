n=int(input())
a=list(map(int, input().split()))

for i in range(n):
    idx=-1
    for j in range(i):
        if a[i]<a[j]:
            idx=j+1
    print(idx)
