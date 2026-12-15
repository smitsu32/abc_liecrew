s=list(input())
t=list(input())
n,m=len(s),len(t)

for i in range(min(n,m)):
    if s[i]!=t[i]:
        print(i+1)
        exit()

if n==m:
    print(0)
else:
    print(min(n,m)+1)
