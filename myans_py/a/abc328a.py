n,x=map(int,input().split())
s=list(map(int,input().split()))

a=[]
for i in range(n):
    if s[i]<=x:
        a.append(s[i])
print(sum(a))
