n=int(input())
s=[input() for _ in range(n)]

io=False

ans=0
for i in range(n):
    if s[i]=='login':
        io=True
    elif s[i]=='logout':
        io=False
    elif s[i]=='private' and not io:
        ans+=1

print(ans)
