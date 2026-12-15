import glob
for f in glob.glob('inp*/*'):
 o=open('out'+f[2:-2]+'out','w')
 for l in open(f):
  w,g=l.split();w=int(w);a={i+i//w for i,c in enumerate(g)if'#'<c};s,e=map(g.find,'SE');q={s+s//w};n=0
  while q and e+e//w not in q:a-=q;q={x+d for x in q for d in(1,-1,-~w,~w)}&a;n+=1
  print(q and n or-1,file=o)