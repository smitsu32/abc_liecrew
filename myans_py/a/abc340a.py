a,b,d=map(int,input().split())

n=(b-a)//d+1
ans=[]
for i in range(n):
    j=a+i*d
    ans.append(j)

print(*ans)
