s=[input() for i in range(2)]
d1,d2=(s[0][0],s[1][1]),(s[0][1],s[1][0])
if ('A','D') in (d1,d2) or ('D','A') in (d1,d2):
    print('No')
else:
    print('Yes')
