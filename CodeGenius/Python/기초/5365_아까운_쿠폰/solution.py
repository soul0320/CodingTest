n=int(input());c=0 
for v in 50000,10000,5000,1000,500,100,50,10:c+=n//v;n%=v 
print(c)