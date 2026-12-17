from math import* 
n,*a=map(int,open(0).read().split());g=0 
for x in a:g=gcd(g,x) 
print(g)