n,m=map(int,input().split())
s=[input() for i in range(n)]

ans=[0]*n
for i in range(m):
    t=input()
    f=False
    for j in range(n):
        if s[j]==t:
            ans[j]+=1
            f=True
    if f: continue
    
    cnt=[0]*n #違うの
    sml=[]
    for j in range(n):
        if len(s[j])!=len(t): continue
        else:
            for k in range(len(t)):
                if s[j][k]!=t[k]:
                    cnt[j]+=1
            if cnt[j]<=1:
                sml.append(j)
    if len(sml)==1:
        ans[sml[0]]+=1

print(*ans,sep='\n')
