a,b,c,n,*y=map(int,open(0).read().split()) 
print(sum(a<=x<=c for x in y),sum(b<=x<=c for x in y),sum(a<=x<b for x in y),sep='\n')