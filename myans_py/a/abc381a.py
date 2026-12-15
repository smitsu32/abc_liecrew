n=int(input())
s=input()

if n%2==0 or s[n//2]!='/':
    print('No')
    exit()
    
for i in range(n//2):
    if s[i]=='1' and s[-1-i]=='2':
        continue
    else:
        print('No')
        exit()
print('Yes')
