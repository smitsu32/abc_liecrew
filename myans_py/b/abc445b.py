n=int(input())
s=[input() for i in range(n)]

mx=0
for i in range(n):
    mx=max(mx,len(s[i]))

for i in range(n):
    l=(mx-len(s[i]))//2
    print('.'*l+s[i]+'.'*l)
