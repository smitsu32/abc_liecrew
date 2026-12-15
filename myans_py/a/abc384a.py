n,c1,c2=input().split()
n=int(n)

s=list(input())
for i in range(len(s)):
    if s[i]!=c1:
        s[i]=c2
print(*s,sep='')
