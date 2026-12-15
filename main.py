import glob
for p in glob.glob('/input/*')or['/dev/stdin']:
 t=open(p).read().split()[1:];w=open(p.replace('in','out'),'w')
 while t:
  S='#';r,c=map(int,t[:2]);g=S*c+S.join(t[2:2+r])+S*c+S;t=t[2+r:];s,e=map(g.find,'SE');v=q={s};d=0
  while q and{e}-v:q={p+x for p in q for x in(1,-1,c+1,~c)if g[p+x]>S}-v;v|=q;d+=1
  print([d,-1][not q],file=w)