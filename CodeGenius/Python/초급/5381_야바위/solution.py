n,m,*v=map(int,open(0).read().split());p=v[-1] 
for a,b in zip(v[:2*m:2],v[1:2*m:2]):p=b if p==a else a if p==b else p 
print(p)