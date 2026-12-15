n=int(input())
tt=[]
ms=0
for i in range(n):
    ti=input()
    tt.append(ti)
    ms=max(ms,len(ti))

t=[]
for i in range(n):
    ti=tt[i]
    if len(ti)<ms:
        ti=ti+'*'*(ms-len(ti))
    t.append(ti)

t=[list(reversed(i)) for i in zip(*t)]
for i in t:
    while True:
        if i[-1]=='*':
            i=i[:-1]
        else:
            break
    
    print(*i,sep='')
