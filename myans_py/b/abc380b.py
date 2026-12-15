s=input()
# f=False
t=0
ans=[]

for i in range(len(s)):
    if s[i]=='|':
        if t!=0:
            ans.append(t)
            t=0
            f=False
    else:
        t+=1
print(*ans)
