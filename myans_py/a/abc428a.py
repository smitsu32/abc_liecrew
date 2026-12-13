s,a,b,x=map(int, input().split())

div=x//(a+b)
ans=s*a*div + min(a,x%(a+b))*s

print(ans)
