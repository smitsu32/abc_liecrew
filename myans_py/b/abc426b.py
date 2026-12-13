s=list(input())
s.sort()

if s[0]!=s[1]:
    print(s[0])
else:
    print(s[-1])
