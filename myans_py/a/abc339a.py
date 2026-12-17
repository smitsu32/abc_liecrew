s=list(input())
s=s[::-1]
ans=[]
for i in s:
    if i=='.':
        break
    ans.append(i)

ans.reverse()
print(*ans,sep='')
