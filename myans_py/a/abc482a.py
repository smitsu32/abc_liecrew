s=input()
cnt=0
for i in s:
    if i=='o':
        cnt+=1
print('even' if cnt%2==0 else 'odd')
