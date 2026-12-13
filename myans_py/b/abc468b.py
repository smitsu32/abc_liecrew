m,d=map(int, input().split())
s=input()

f=[1]*m
for i in range(m):
    if s[i]=='G':
        f[i]=0
        for j in range(1,d+1):
            if i+j<m: f[i+j]=0
            if i-j>=0: f[i-j]=0

print(sum(f))
