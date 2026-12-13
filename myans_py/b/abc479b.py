n=int(input())
s=input()

ans,cnt=0,0
for i in range(n):
    if s[i]=='S':
        cnt=0
    else:
        cnt+=1
    ans=max(ans,cnt)
print(ans)
