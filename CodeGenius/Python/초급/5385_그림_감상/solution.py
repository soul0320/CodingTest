g=[input()for _ in range(4)] 
print(['no','yes'][any((g[i][j]+g[i][j+1]+g[i+1][j]+g[i+1][j+1]).count('O')<2for i in range(3)for j in range(3))])