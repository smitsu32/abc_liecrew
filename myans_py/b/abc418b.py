s=input()
n=len(s)

mx=0
for i in range(n-2):
    for j in range(i+2,n):
        if not s[i]==s[j]=='t':
            continue
    
        x=0
        for k in range(i,j+1):
            if s[k]=='t':
                x+=1

        mx=max(mx,(x-2)/(j-i-2+1))

print(mx)
