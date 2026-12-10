import glob,bisect
p=glob.glob('/in*/*')[0]
o=open('/out'+p[3:-2]+'out','w')
for r in[*open(p)][2::2]:
 t=[]
 for v in map(int,r.split()):
  j=bisect.bisect(t,v);t[j:j+1]=v+1,
 print(len(t),file=o)