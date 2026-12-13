n=int(input())
t,a=input(),input()

for i in range(n):
    if t[i]==a[i]=='o':
        print('Yes')
        exit()
print('No')
