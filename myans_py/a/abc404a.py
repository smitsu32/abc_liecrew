s=set(input())
for i in range(26):
    if chr(i+97) not in s:
        print(chr(i+97))
        exit()
