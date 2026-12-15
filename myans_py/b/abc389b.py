x=int(input())
i,now=1,1
while True:
    if x==now:
        print(i)
        exit()
    i+=1
    now*=i
