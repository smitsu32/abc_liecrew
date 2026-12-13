n,q=map(int,input().split())
k=list(map(int,input().split()))
f=[i+1 for i in range(n)] #表裏

for i in range(q):
    tmp=[]
    for j in range(k[i]):
        tmp.append(-f[j])
    f=tmp[::-1]+f[k[i]:]
print(*f, sep='\n')
