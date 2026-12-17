x, y = map(int, input().split())

if x - y >= 4:
    print("No")
elif y - x >= 3:
    print("No")
else:
    print("Yes")
