abc=list(map(int, input().split()))
abc.sort(reverse=True)
print(*abc,sep='')
