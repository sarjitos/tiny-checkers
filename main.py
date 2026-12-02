import os,json,random as R,urllib.request as U
C=[[] for _ in range(32)];Q=[[] for _ in range(32)];M=[0]*32;A=[0]*32;K=[0]*32
for i in range(32):
 r=i//4;c=(i%4)*2+(r%2==1);e=8-abs(2*c-7);M[i]=(7-r)*4+(7-c)//2;A[i]=r*7+e+(6 if r==0 else 0);K[i]=e+7-abs(2*r-7)
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8:
   j=x*4+y//2;Q[i].append((j,a));X,Y=x+a,y+b
   if 0<=X<8 and 0<=Y<8:C[i].append((j,X*4+Y//2))
g=R.Random(1234567);Z=[[g.getrandbits(64) for _ in range(5)] for _ in range(32)]
T={};N=0;B=10000;I=-10**9
class X(Exception):pass
def F(b,s,q,p,t,a,o):
 f=False
 for m,l in C[q]:
  v=b[m]
  if v*s<0 and b[l]==0 and (abs(p)==2 or (l//4-q//4)*s>0):
   f=True;w=abs(p)==1 and l//4==(7 if s==1 else 0);n=p*2 if w else p;b[q]=0;b[m]=0;b[l]=n
   if w:o.append((t+(l,),a+(m,)))
   else:F(b,s,l,n,t+(l,),a+(m,),o)
   b[q]=p;b[m]=v;b[l]=0
 if not f and a:o.append((t,a))
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:F(b,s,i,p,(i,),(),o)
 return o
def V(b,s):
 c=G(b,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   if abs(p)==2:
    for d,_ in Q[i]:
     if b[d]==0:m.append(((i,d),()))
   else:
    for d,e in Q[i]:
     if b[d]==0 and e==s:m.append(((i,d),()))
 return m
def H(b):
 h=0
 for i,p in enumerate(b):
  if p:h^=Z[i][p+2]
 return h
def Mk(b,s,m,h):
 t,a=m;p=b[t[0]];h^=Z[t[0]][p+2];b[t[0]]=0;v=[]
 for c in a:
  x=b[c];v.append(x);h^=Z[c][x+2];b[c]=0
 e=t[-1];n=p
 if abs(p)==1 and e//4==(7 if s==1 else 0):n=p*2
 h^=Z[e][n+2];b[e]=n;return h,(t,a,v,p,n)
def Um(b,m,u,h):
 t,a,v,p,n=u;e=t[-1];h^=Z[e][n+2];b[e]=0
 for c,x in zip(a,v):b[c]=x;h^=Z[c][x+2]
 b[t[0]]=p;h^=Z[t[0]][p+2];return h
def Ev(b,s):
 x=0
 for i,p in enumerate(b):
  if p==1:x+=100+A[i]
  elif p==2:x+=300+K[i]
  elif p==-1:x-=100+A[M[i]]
  elif p==-2:x-=300+K[M[i]]
 return x*s
def Om(b,s,ms,t):
 def k(m):
  if m==t:return 100000
  p,a=m
  if a:return 1000+sum(100 if abs(b[c])==1 else 300 for c in a)
  x=b[p[0]];return (A[p[-1]]-A[p[0]]) if abs(x)==1 else (K[p[-1]]-K[p[0]])
 ms.sort(key=k,reverse=True);return ms
def Qs(b,s,a,be,h):
 global N;N+=1
 if N>B:raise X
 v=Ev(b,s)
 if v>=be:return be
 if v>a:a=v
 for m in G(b,s):
  h2,u=Mk(b,s,m,h);v=-Qs(b,-s,-be,-a,h2);h=Um(b,m,u,h2)
  if v>=be:return be
  if v>a:a=v
 return a
def S(b,s,d,a,be,y,h):
 global N;N+=1
 if N>B:raise X
 e=T.get((h,s))
 if e and e[0]>=d:
  _,v,f,_=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 ms=V(b,s)
 if not ms:return -100000+y
 if d==0:return Qs(b,s,a,be,h)
 t=e[3] if e else None;ms=Om(b,s,ms,t);w=I;z=None;c=a
 for m in ms:
  h2,u=Mk(b,s,m,h);v=-S(b,-s,d-1,-be,-c,y+1,h2);h=Um(b,m,u,h2)
  if v>w:w,z=v,m
  if w>c:c=w
  if c>=be:break
 f=2 if w<=a else 1 if w>=be else 0
 if len(T)>300000:T.clear()
 T[(h,s)]=(d,w,f,z);return w
def Bm(b,s,h):
 global N
 ms=V(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 w=b[:];r=ms[0]
 try:
  for d in range(1,64):
   N=0
   try:
    a=I;cb=None;cv=I
    for m in Om(b,s,list(ms),None):
     h2,u=Mk(b,s,m,h);v=-S(b,-s,d-1,I,-a,1,h2);h=Um(b,m,u,h2)
     if v>cv:cv,cb=v,m
     if v>a:a=v
    r=cb
   except X:break
 finally:b[:]=w
 return r
def Sn(i):
 r=i//4;c=(i%4)*2+(r%2==1);return chr(97+c)+str(r+1)
def Pb(o):
 p=o.get('position','').split()
 if not p:return None
 b=[[0,1,2,-1,-2]['.bBwW'.find(c)] for c in p[0]]
 c=o.get('colour') or (p[1] if len(p)>1 else 'b')
 return b,1 if c in('black','b') else -1
def J(u,r,d):
 q=U.Request(u+r,json.dumps(d).encode(),{'Content-Type':'application/json'},'POST')
 return json.loads(U.urlopen(q,timeout=10).read())
def main():
 u=os.environ.get('MAKEFUN_ENV_URL','')
 if not u:return
 for _ in range(30):
  try:d=J(u,'/game',{})
  except Exception:return
  if d.get('status')=='done':return
  while d.get('status')=='your_move':
   z=Pb(d)
   if not z:return
   b,s=z
   m=Bm(b,s,H(b))
   if m is None:return
   v=''.join(Sn(x) for x in m[0])
   l=d.get('legal_moves')
   if l and v not in l:v=l[0]
   try:d=J(u,'/move',{'game':d.get('game'),'move':v})
   except Exception:return
if __name__=='__main__':main()
