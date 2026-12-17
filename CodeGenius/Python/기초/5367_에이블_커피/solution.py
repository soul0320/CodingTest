a=open(0).read().split();r=[x for x in dict.fromkeys(a)if a.count(x)>2] 
print(len(r),*r,sep='\n')