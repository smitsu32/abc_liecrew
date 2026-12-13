x=int(input())
cnt=[0]*10
while x:
    cnt[x%10]+=1
    x//=10

f,mx=True,0
for i in range(10):
    if i==0 and cnt[i]>0:
        f=False
    if not f and i>0 and cnt[i]>0:
        mx=i
        break

l=[]
if mx!=0:
    l.append(str(mx))
    cnt[mx]-=1
for i in range(10):
    if cnt[i]>0:
        l+=str(i)*cnt[i]

print(*l,sep='')
