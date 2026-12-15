import glob,re as r;f,=glob.glob('input/*');o=open('output/'+f[6:-2]+'out','w')
for c,g in r.findall(r'(\d+)\D([SE#.]+)',open(f).read()):
 g,t=r.sub(p:='.'*int(c),r'\g<0>#',g),0
 while'E'in g and t<99:g=r.sub(f'[E.](?:(?=S|{p}S)|(?<=S.)|(?<=S{p}.))','S',g);t+=1
 print(-1if'E'in g else t,file=o)