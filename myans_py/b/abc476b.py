n=int(input())
s,t=input(),input()

if len(s)!=len(t):
    print('No')
    exit()

for i in range(len(s)):
    if t[i]=='*':
        continue
    if s[i]!=t[i]:
        print('No')
        exit()
print('Yes')
