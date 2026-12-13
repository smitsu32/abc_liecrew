n,m=map(int,input().split())
a=list(map(int,input().split()))

f=[1]*m

for i in range(n):
    f[a[i]-1]=0
    if sum(f)==0:
        print(n-i)
        exit()
print(0)
