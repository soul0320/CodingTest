n,*v=map(int,open(0).read().split());p=list(zip(v[::2],v[1::2])) 
print(sum((a-b)%3==1for a,b in p),sum((b-a)%3==1for a,b in p))