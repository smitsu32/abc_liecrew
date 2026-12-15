s=input()
n=len(s)

ans=0
for i in range(n):
    for d in range(1,n):
        j,k=i+d,i+2*d
        if k<n and (s[i],s[j],s[k])==('A','B','C'):
            ans+=1

print(ans)
