M=lambda x:sorted(x)[len(x)//2];import os
i,o=[os.getenv(f'MAKEFUN_{x}_DIR')for x in('INPUT','OUTPUT')]
f=os.listdir(i)[0]
t,v=zip(*[x for x in zip(*eval(*open(i+'/'+f)).values())if x[1]>.15]);m=len(v)//8
l,s='insufficient_data','null'
if t[-1]-t[0]>13<m*8:
 b=M(v[:15]);g=[M(v[k*m:k*m+m])/b for k in range(8)];p=max(g)
 if p<9/8:l='no_change'
 else:
  l='spike_recovery'if g[-1]<.8*p else'sustained_rise'if g[-1]>1.1*g[-2]else'step_stable';j=g.index(p)*m
  while j and M(v[j:j+2])/b>min(1.3,p/4+.8):j-=1
  s=t[j]
open(o+'/'+f[:-2]+'out','w').write(f'{{"label":"{l}","onset_time":{s}}}')