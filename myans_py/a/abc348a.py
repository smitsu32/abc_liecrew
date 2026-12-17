n=int(input())

a=''
for i in range(n):
    if (i+1)%3==0:
        a+='x'
    else:
        a+='o'

print(a)
