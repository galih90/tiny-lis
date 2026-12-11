import glob
from bisect import*
for p in glob.glob('/input/*.in'):
 a=map(int,open(p).read().split());w=open('/output'+p[6:-3]+'.out','w')
 for _ in range(next(a)):
  b=[]
  for _ in range(next(a)):
   j=bisect_left(b,x:=next(a));b[j:j+1]=[x]
  print(len(b),file=w)
