import glob,re
f=glob.glob('input/*')[0];o=open(f'output/{f[6:-2]}out','w')
for C,g in re.findall(r'\d+ (\d+)(\D+)',open(f).read()):
 C=int(C);g='#'*C+g+'#'*C;d={g.find('S'):0};q=[*d]
 for p in q:
  for n in p+C+1,p-C-1,p+1,p-1:
   if(n in d)<(g[n]>'#'):q+=n,;d[n]=d[p]+1
 print(d.get(g.find('E'),-1),file=o)