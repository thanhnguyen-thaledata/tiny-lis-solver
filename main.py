import bisect,os
a=os.environ.get('MAKEFUN_INPUT_DIR','/input')
b=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(a)[0]
d=map(int,open(a+'/'+n).read().split())
f=open(b+'/'+n[:-2]+'out','w')
for _ in range(next(d)):
 v=[]
 for _ in range(next(d)):
  j=bisect.bisect_left(v,x:=next(d));v[j:1+j]=x,
 print(len(v),file=f)
