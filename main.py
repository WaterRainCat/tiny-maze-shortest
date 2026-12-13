import os
f=os.listdir('/input')[0];t=iter(open('/input/'+f).read().split());N=next;o=''
for _ in range(int(N(t))):
 R,C=int(N(t)),int(N(t));g='#'.join(N(t)for _ in range(R));s=g.find('S');q=[(s,0)];v={s};a=-1
 for p,d in q:
  if g[p]=='E':a=d;break
  for n in(p+1,p-1,p-~C,p+~C):
   if 0<=n<len(g)and g[n]!='#'and n not in v:v|={n};q+=(n,d+1),
 o+=f'{a}\n'
os.makedirs('/output',exist_ok=1);open('/output/'+f[:-2]+'out','w').write(o)
