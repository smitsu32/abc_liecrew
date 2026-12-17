s=input()
su,sl=s.upper(),s.lower()

if s[0]==su[0] and s[1:]==sl[1:]:
    print('Yes')
else:
    print('No')
