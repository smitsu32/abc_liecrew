n=int(input())

if n%2==0:
    m=n//2-1
    ans='-'*m+'='*2+'-'*m
else:
    m=n//2
    ans='-'*m+'='+'-'*m

print(ans)
