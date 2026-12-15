s=[input() for _ in range(8)]
r,c=set(),set()

for i in range(8):
    for j in range(8):
        if s[i][j]=='#':
            c.add(j)
            r.add(i)

ans=0
for i in range(8):
    for j in range(8):
        if i in r or j in c:
            continue
        else:
            ans+=1
print(ans)
