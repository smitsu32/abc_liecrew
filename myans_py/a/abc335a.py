s=list(input())
num='01234567890'
for i in range(len(num)-1):
    if s[-1]==num[i]:
        s[-1]=num[i+1]
        break
print(''.join(s))
