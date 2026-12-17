a=list(map(int,input().split()))
b=list(map(int,input().split()))
sa,sb=sum(a),sum(b)
print(max(0,sa-sb+1))
