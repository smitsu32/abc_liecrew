s=list(input())
n=len(s)
t=[]
for i in range(n):
    if s[i]=='.':
        continue
    else:
        t.append(s[i])
print(*t,sep='')
