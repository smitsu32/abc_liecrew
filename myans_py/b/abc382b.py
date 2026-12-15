n,d=map(int, input().split())
s=list(input())
s=s[::-1]

for i in range(n):
    if s[i]=='@' and d>0:
        s[i]='.'
        d-=1

print(*s[::-1],sep='')
