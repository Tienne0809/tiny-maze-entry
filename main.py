import glob
for f in glob.glob('in*/*'):
 w=open(f'output/{f[6:-2]}out','w')
 for l in open(f):
  c,g=l.split();c=int(c);o=sum(1<<i+i//c for i,x in enumerate(g)if x!='#');s,e=map(g.find,'SE');q,e=1<<s+s//c,1<<e+e//c;t=0
  while q and~q&e:q=(q<<1|q>>1|q<<c+1|q>>c+1)&o;o-=q;t+=1
  print(t*(q&e>0)or-1,file=w)