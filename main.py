import json,os
from statistics import median as M
def s(t,v):
 n=len(v)
 q=sorted(v)
 for k in range(n-1):
  if q[k+1]>=2.5*q[k] and q[k]<.3*q[(k+n)//2] and q[k//2]<.1*q[(k+n)//2] and k<n-3:
   c=q[k]
   break
 else:
  c=.3*M(v)
 a=[(x,y) for x,y in zip(t,v) if y>c]
 m=len(a)
 if m<15 or a[-1][0]-a[0][0]<14:
  return 'insufficient_data',None
 w=[y for _,y in a]
 b=[M(w[i*m//8:(i+1)*m//8]) for i in range(8)]
 B=M(b[:2])
 L=M(b[6:])
 Y=L/B
 P=max(b)
 pk=b.index(P)
 ji=max(range(7),key=lambda i:b[i+1]/b[i])
 J=b[ji+1]/b[ji]
 def C(h):
  return next((a[i][0] for i in range(m-4) if all(w[j]>h for j in range(i,i+5))),None)
 l=None
 o=None
 if P>=1.6*B and Y<1.45 and pk<=5:
  l='spike_recovery'
  o=a[pk*m//8][0]
 elif Y>=1.12 and J>=1.15 and (b[ji+1]-b[ji])/(L-B)>=.6 and max(b[:ji+1])<=1.3*B:
  l='step_stable'
  o=C((B+L)/2) or a[(ji+1)*m//8][0]
 elif Y>=1.45:
  l='sustained_rise'
  o=C(1.25*B) or C(1.2*B)
 if l is not None:
  return l,o
 if M(b[2:5])/B<1.35:
  for k in range(2,6):
   if m-k-10<0:
    continue
   r=M(w[m-k-10:m-k])
   if r<1.25*B and min(w[m-k:])>1.6*r and a[-1][0]-(a[m-k-1][0]+a[m-k][0])/2<7:
    return 'insufficient_data',None
 return 'no_change',None
if __name__=='__main__':
 I=os.getenv('MAKEFUN_INPUT_DIR','/input')
 O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
 os.makedirs(O,exist_ok=True)
 for f in sorted(os.listdir(I)):
  if f.endswith('.in'):
   d=json.load(open(I+'/'+f))
   l,o=s(d['timestamps'],d['values'])
   open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'label':l,'onset_time':o})+'\n')
