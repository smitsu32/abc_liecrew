d=input()
ans=''
for i in d:
    if i=='N': ans+='S'
    elif i=='E': ans+='W'
    elif i=='S': ans+='N'
    else: ans+='E'
print(ans)
