s=input()
t=set(input())
n=len(s)

for i in range(1,n):
    if s[i].upper()==s[i]:
        if s[i-1] not in t:
            print('No')
            exit()
print('Yes')
