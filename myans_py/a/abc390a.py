a=list(map(int,input().split()))
b=sorted(a)

for i in range(4):
    c=a[:]
    c[i],c[i+1]=c[i+1],c[i]
    if c==b:
        print('Yes')
        exit()
print('No')
