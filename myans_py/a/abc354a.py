h=int(input())

bnow=0
for i in range(10**3):
    bnow+=2**i
    if bnow>h:
        print(i+1)
        exit()
