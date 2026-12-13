import os
from bisect import bisect_left as b
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(I)[0]
a=[*map(int,open(I+'/'+f).read().split())];i=1;r=[]
while i<len(a):
 n=a[i];i+=1;t=[]
 for x in a[i:i+n]:j=b(t,x);t[j:j+1]=x,
 i+=n;r+=len(t),
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,r)))
