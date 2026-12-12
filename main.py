import os,sys
from bisect import*
def f(d):
 a=[*map(int,d.split())];i=1;o=[]
 for _ in range(a[0]):
  n=a[i];i+=1;t=[]
  for x in a[i:i+n]:j=bisect_left(t,x);t[j:j+1]=[x]
  i+=n;o+=[str(len(t))]
 return"\n".join(o)
if os.path.isdir('/input'):
 os.makedirs('/output',exist_ok=1)
 for p in os.listdir('/input'):
  if p.endswith('.in'):open('/output/'+p[:-3]+'.out','w').write(f(open('/input/'+p).read()))
else:print(f(sys.stdin.read()))
