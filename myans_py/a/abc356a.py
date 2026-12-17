n,l,r=map(int,input().split())

a=[i+1 for i in range(n)]
b=a[:l-1]+a[l-1:r][::-1]+a[r:]
print(*b)
