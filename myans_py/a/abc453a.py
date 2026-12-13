n=int(input())
s=input()

t=''
f=True
for i in range(n):
    if f and s[i]!='o':
        f=False
    if not f:
        t+=s[i]
print(t)
