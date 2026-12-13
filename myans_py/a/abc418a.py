n=int(input())
s=input()
s=s[::-1]
if n>=3 and s[:3]=='aet':
    print('Yes')
else:
    print('No')
