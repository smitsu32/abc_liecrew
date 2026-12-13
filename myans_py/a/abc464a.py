s=input()
e,w=0,0
for i in s:
    if i=='E':
        e+=1
    else:
        w+=1

if e>w:
    print('East')
else:
    print('West')
