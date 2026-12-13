n=int(input())
s=list(input().split())

l=[['a','b','c'],['d','e','f'],['g','h','i'],['j','k','l'],['m','n','o'],['p','q','r','s'],['t','u','v'],['w','x','y','z']]

ans=''
for i in range(n):
    si=s[i][0]
    for j in range(8):
        if si in l[j]:
            ans+=str(2+j)
            break

print(ans)
