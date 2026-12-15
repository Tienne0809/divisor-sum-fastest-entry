import sys,os
from math import gcd
B=(2,325,9375,28178,450775,9780504,1795265022)
def _sp():
 s=bytearray(b'\x01')*1001;s[0:2]=b'\x00\x00'
 for i in range(2,32):
  if s[i]:s[i*i::i]=b'\x00'*len(s[i*i::i])
 return[i for i in range(1001)if s[i]]
SP=_sp()
def prime(n):
 if n<2:return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p==0:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in B:
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x==1 or x==n-1:continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n):
 c=1
 while True:
  y=2;g=r=q=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(256,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=256
   r<<=1
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g!=n:return g
  c+=1
def fac(n,d):
 if n==1:return
 if prime(n):d[n]=d.get(n,0)+1;return
 p=rho(n);fac(p,d);fac(n//p,d)
def strip(n,d):
 for p in SP:
  if p*p>n:break
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
 return n
def sig(d):
 s=1
 for p,e in d.items():s*=(pow(p,e+1)-1)//(p-1)
 return s
CS=r'''
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;typedef __uint128_t u128;
static u64 NN,NINV,R2,ONE;
u64 redc(u128 T){u64 m=(u64)T*NINV;u64 t=(u64)((T+(u128)m*NN)>>64);if(t>=NN)t-=NN;return t;}
u64 mm(u64 a,u64 b){return redc((u128)a*b);}
void ctx(u64 n){NN=n;u64 inv=1;for(int i=0;i<6;i++)inv*=2-n*inv;NINV=-inv;
u64 r64=(u64)(((u128)1<<64)%n);R2=(u64)((u128)r64*r64%n);ONE=redc(R2);}
u64 tom(u64 a){return redc((u128)a*R2);}
u64 pw(u64 a,u64 d){u64 r=ONE;while(d){if(d&1)r=mm(r,a);a=mm(a,a);d>>=1;}return r;}
int isp(u64 n){if(n<2)return 0;u64 s[]={2,3,5,7,11,13,17,19,23,29,31,37};
for(int i=0;i<12;i++){if(n%s[i]==0)return n==s[i];}
ctx(n);u64 d=n-1;int r=0;while(!(d&1)){d>>=1;r++;}
u64 B[]={2,325,9375,28178,450775,9780504,1795265022};u64 nm1=tom(n-1);
for(int i=0;i<7;i++){u64 a=B[i]%n;if(!a)continue;u64 x=pw(tom(a),d);
if(x==ONE||x==nm1)continue;int ok=0;
for(int j=1;j<r;j++){x=mm(x,x);if(x==nm1){ok=1;break;}}
if(!ok)return 0;}return 1;}
static u64 st=88172645463325252ULL;
u64 rnd(){st+=0x9e3779b97f4a7c15ULL;u64 z=st;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
u64 gg(u64 a,u64 b){while(b){u64 t=a%b;a=b;b=t;}return a;}
u64 rho(u64 n){if(!(n&1))return 2;if(n%3==0)return 3;ctx(n);
while(1){u64 y=tom(rnd()%n),c=tom(rnd()%(n-1)+1),m=128,g=1,r=1,q=ONE,x=0,ys=0;
while(g==1){x=y;for(u64 i=0;i<r;i++){y=mm(y,y)+c;if(y>=n)y-=n;}u64 k=0;
while(k<r&&g==1){ys=y;u64 lim=r-k<m?r-k:m;
for(u64 i=0;i<lim;i++){y=mm(y,y)+c;if(y>=n)y-=n;q=mm(q,x>y?x-y:y-x);}
g=gg(q,n);k+=m;}r<<=1;}
if(g==n){g=1;while(g==1){ys=mm(ys,ys)+c;if(ys>=n)ys-=n;g=gg(x>ys?x-ys:ys-x,n);}}
if(g!=n)return g;}}
void fac(u64 n){if(n==1)return;if(isp(n)){printf("%llu ",n);return;}
u64 p=rho(n);fac(p);fac(n/p);}
int main(){u64 n;while(scanf("%llu",&n)==1){fac(n);printf("\n");}return 0;}
'''
def cfac(hard):
 try:
  import subprocess,shutil,tempfile
  cc=shutil.which('gcc') or shutil.which('cc')
  if not cc:return {}
  with tempfile.TemporaryDirectory() as td:
   src=td+'/f.c';exe=td+'/f'
   open(src,'w').write(CS)
   subprocess.run([cc,'-O1','-o',exe,src],check=True,capture_output=True,timeout=20)
   inp=' '.join(str(h[1])for h in hard).encode()
   out=subprocess.run([exe],input=inp,capture_output=True,timeout=20,check=True).stdout.decode().splitlines()
  if len(out)!=len(hard):return {}
  done={}
  for j,line in enumerate(out):
   d={};prod=1
   for t in line.split():
    p=int(t);d[p]=d.get(p,0)+1;prod*=p
   if prod!=hard[j][1]:return {}
   done[j]=d
  return done
 except Exception:
  return {}
def solve(data):
 a=list(map(int,data.split()))
 if not a:return b""
 n=a[0];xs=a[1:1+n]
 if len(xs)<n:xs=a[1:]
 res={};hard=[]
 for x in xs:
  if x in res or any(h[0]==x for h in hard):continue
  d={};m=strip(x,d)
  if m==1:res[x]=sig(d)
  elif prime(m):d[m]=d.get(m,0)+1;res[x]=sig(d)
  else:hard.append((x,m,d))
 import time
 t0=time.perf_counter();done={};tried=False
 for j,(x,m,d) in enumerate(hard):
  el=time.perf_counter()-t0
  if not tried and j and len(hard)-j>=8 and el>0.06:
   tried=True
   if el/j*(len(hard)-j)>0.3:
    for k,e in cfac(hard[j:]).items():done[j+k]=e
  e=done.get(j)
  if e is None:
   e={};fac(m,e)
  for p,k in e.items():d[p]=d.get(p,0)+k
  res[x]=sig(d)
 return ("\n".join(str(res[x]) for x in xs)+"\n").encode()
def main():
 args=sys.argv[1:]
 if args:
  for f in args:
   out=solve(open(f,'rb').read())
   if '/input/' in f:
    os.makedirs('/output',exist_ok=True)
    open('/output/'+os.path.basename(f).rsplit('.',1)[0]+'.out','wb').write(out)
   else:sys.stdout.buffer.write(out)
  return
 try:
  ins=sorted(f for f in os.listdir('/input') if f.endswith('.in'))
 except OSError:
  ins=[]
 if ins:
  os.makedirs('/output',exist_ok=True)
  for f in ins:
   open('/output/'+f[:-3]+'.out','wb').write(solve(open('/input/'+f,'rb').read()))
  return
 sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
if __name__=='__main__':main()
