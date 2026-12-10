import bisect,glob
f=glob.glob('/in*/*')[0]
w=open('/out'+f[3:-2]+'out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):
  i=bisect.bisect(d,x);d[i:i+1]=x+1,
 print(len(d),file=w)