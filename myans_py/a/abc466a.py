n=int(input())
x=list(map(int, input().split()))

f=False
for i in x:
    if i>=0:
        f=True
        break

print('No' if f else 'Yes')
