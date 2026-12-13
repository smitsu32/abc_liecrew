s=input()
ans=[]
for i in s:
    if i.upper() == i:
        ans.append(i)

print(*ans, sep='')
