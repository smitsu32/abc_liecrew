s=input()
n=len(s)

up,low=0,0
for i in range(n):
    if s[i]==s[i].upper():
        up+=1
    else:
        low+=1

if up>low:
    print(*s.upper(), sep='')
else:
    print(*s.lower(),sep='')
