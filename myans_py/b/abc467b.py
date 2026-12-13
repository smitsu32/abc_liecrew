n=int(input())

ans=0
for i in range(n):
    a,b,s=input().split()
    a,b=int(a),int(b)
    if s=='keep':
        ans+=b-a

print(ans)
