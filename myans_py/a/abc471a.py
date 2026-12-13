a,b=map(int, input().split())
s,d,t,div=a+b,a-b,a*b,a/b
print('Nine' if 9 in (s,d,t,div) else 'Nein')
