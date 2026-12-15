import os,sys
from math import gcd,isqrt
PS=[n for n in range(2,1000)if all(n%p for p in range(2,int(n**.5)+1))]
def P(n):
 d=n-1;s=0
 while d&1<1:d//=2;s+=1
 for a in PS[:12]:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 for c in range(1,999):
  y=x=2;q=g=r=1
  while g<2 and r<1<<21:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    z=y
    for _ in range(min(256,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=256
   r*=2
  if g==n:
   g=1
   while g<2:
    z=(z*z+c)%n;g=gcd(x-z,n)
  if 1<g<n:return g
def F(n,t):
 for p in PS:
  if p*p>n:
   if n>1:t[n]=t.get(n,0)+1
   return
  while n%p<1:n//=p;t[p]=t.get(p,0)+1
 if P(n):t[n]=t.get(n,0)+1;return
 r=isqrt(n)
 if r*r==n:F(r,t);F(r,t);return
 d=R(n);F(d,t);F(n//d,t)
def S(n):
 t={};F(n,t);s=1
 for p,e in t.items():s*=(p**(e+1)-1)//(p-1)
 return s
d=os.getenv('MAKEFUN_INPUT_DIR','/input')
try:f=[x for x in os.listdir(d)if x.endswith('.in')][0]
except:f=None
a=list(map(int,(open(d+'/'+f).read()if f else sys.stdin.read()).split()))
o='\n'.join(str(S(n))for n in a[1:a[0]+1])+'\n'
if f:open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
else:sys.stdout.write(o)
