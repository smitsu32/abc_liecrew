n=int(input())
a=list(map(int,input().split()))
f=True
for i in range(n-1):
    if not a[i]<a[i+1]:
        f=False
print('Yes'if f else 'No')
