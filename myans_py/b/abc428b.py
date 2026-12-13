from collections import defaultdict
n,k=map(int,input().split())
s=input()
d=defaultdict(int)
for i in range(n-k+1):
    d[s[i:i+k]]+=1

ans=[]
mx=-1
for k,v in d.items():
    if v>mx:
        ans=[k]
        mx=v
    elif v==mx:
        ans.append(k)
ans.sort()
print(mx)
print(*ans)
