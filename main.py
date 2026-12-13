import glob;o=open
def f(s,t=None):
 a=s.read().split();i=1
 while a[i:i+1]:
  r,c=map(int,a[i:(i:=i+2)]);c+=1;g='#'.join(a[i:i+r])+'#'*c;i+=r
  s,e=map(g.find,'SE');d=[0]*len(g);q=[s]
  for x in q:
   for y in x-1,x+1,x-c,x+c:
    if g[y]!='#'and d[y]<1:d[y]=d[x]+1;q+=y,
  print(d[e]or-1,file=t)
[f(o(x),o(f'/output/{x[7:-3]}.out','w'))for x in glob.glob('/input/*.in')]or f(o(0))