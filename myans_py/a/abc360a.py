s=input()
r,m=-1,-1
for i in range(len(s)):
    if s[i]=='R':
        r=i
    elif s[i]=='M':
        m=i

print('Yes' if r<m else 'No')
