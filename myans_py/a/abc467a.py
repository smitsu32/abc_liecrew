h,w=map(int,input().split())
# w/(h*h/10000)>=25
print('Yes' if w*10000>=25*h*h else 'No')
