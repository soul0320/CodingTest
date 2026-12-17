n,m,*a=map(int,open(0).read().split()) 
def L(x,b): 
 c=0 
 while x:x//=b;c+=1 
 return c 
print(next((b for b in range(10,63)if sum(L(x,b)for x in a)+n-1<=m),-1))