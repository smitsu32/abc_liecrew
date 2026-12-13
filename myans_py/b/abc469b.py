n=int(input())
s=input()

if n==1:
    if s[0]=='x':
        print(1)
    else:
        print(0)
    exit()

ans=0
if s[0]=='x' and s[1]=='x':
    ans+=1
if s[-1]=='x' and s[-2]=='x':
    ans+=1

for i in range(1,n-1):
    if s[i-1]==s[i]==s[i+1]=='x':
        ans+=1

print(ans)
