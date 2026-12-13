d,f=map(int, input().split())

while True:
    f+=7
    if f>d:
        print(f%d)
        exit()
