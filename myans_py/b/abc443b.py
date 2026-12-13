n,k=map(int,input().split())

ans=(-2*n-1 + (4*n**2-4*n+1+8*(k-1))**0.5)//2
print(int(ans+1))
