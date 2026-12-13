s=list(input())
ans=[]
for i in s:
    if ord('0')<=ord(i)<=ord('9'):
        ans.append(i)

print(''.join(ans))
