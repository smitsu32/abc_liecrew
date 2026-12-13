t=input()
u=input()

n,m=len(t),len(u)

for i in range(n-m+1):
    f=True
    for j in range(m):
        if t[i+j]!='?' and t[i+j]!=u[j]:
            f=False
    if f:
        print('Yes')
        exit()
print('No')
