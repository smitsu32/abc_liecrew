s=input()
t=[]
for i in range(len(s)):
    t.append(s[i])
    t.append('o')
print(''.join(t[:-1]))
