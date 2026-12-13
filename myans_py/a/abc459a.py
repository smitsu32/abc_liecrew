x=int(input())
t=''
h='HelloWorld'
for i in range(len(h)):
    if x-1==i:
        continue
    t+=h[i]
print(t)
