s=input()

ans=0
now='i'
for i in range(len(s)):
    if s[i]==now:
        if now=='i':
            now='o'
        else:
            now='i'
    else:
        ans+=1

if now=='o':
    ans+=1

print(ans)
