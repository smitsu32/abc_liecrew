s=input()
ans=len(s)
f=True
for i in range(len(s)-1):
    if s[i]==s[i+1]=='0' and f:
        f=False
        ans-=1
    else:
        f=True

print(ans)
