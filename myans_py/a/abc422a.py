s=input()
a,b=int(s[0]),int(s[2])

if b==8:
    a+=1
    b=1
else:
    b+=1

ans=str(a)+'-'+str(b)
print(ans)
