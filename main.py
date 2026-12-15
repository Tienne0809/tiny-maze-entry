import sys,glob
for x in glob.glob('/input/*.in')or[0]:
 t=iter(open(x or 0).read().split()[1:])
 if x:sys.stdout=open(f'/output/{x.split("/")[-1][:-3]}.out','w')
 for r in t:
  c=int(next(t))+1;g='#'.join(map(next,[t]*int(r)))+'#'*c;e,q=map(g.find,'ES');q={q};k=-1
  for d in range(len(g)):
   if e in q:k=d;break
   q={x+d for x in q for d in(1,-1,c,-c)if g[x+d]>'#'}
  print(k)
