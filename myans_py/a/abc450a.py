n=int(input())
cur=n
ans=''
for i in range(n):
    ans+=str(cur)+','
    cur-=1

print(ans[:-1])
