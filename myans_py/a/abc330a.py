n,l = map(int, input().split())
a = list(map(int, input().split()))
pas = 0

for x in a:
    if x >= l:
        pas += 1

print(pas)
