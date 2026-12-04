import json,os,http.client
M=1e6
S=[];J=[];MT=[0]*32;KT=[0]*32
def A(b,c):return b*4+(c>>1) if not(b&~7|c&~7) else -1
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=[5,2,4,7,10,14,18,0][r]
 if 2<=r<=5 and 2<=f<=5:a+=2
 if f in(0,7):a-=2

 MT[q]=a;KT[q]=3*(min(f,7-f)+min(r,7-r))-6
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  S.append(A(r+dr,f+df));J.append(A(r+2*dr,f+2*df))
C=(0xF0000000,15);DR=((0,1),(2,3),(0,3))
T={};Y=[0]*256;H=[0]*2048;N=[0,1e9]
class A(Exception):pass
def j(f,c,k,s,o,t,y,v):
 d0,d1=DR[2 if k else s];g=0
 for d in range(d0,d1+1):
  l=J[c*4+d]
  if l<0 or o>>l&1 or not t>>(m:=S[c*4+d])&1:continue
  g=1;u=y|1<<m
  if not k and C[s]>>l&1:v.append(f|l<<5|1024|u<<11)
  else:j(f,l,k,s,o&~(1<<m),t&~(1<<m),u,v)
 if not g and y:v.append(f|c<<5|y<<11)
def G(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;v=[];b=u
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l;j(q,q,K>>q&1,s,o^l,t,0,v)
 if v:return list(dict.fromkeys(v))
 b=u
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l;k=K>>q&1;d0,d1=DR[2 if k else s]
  for d in range(d0,d1+1):
   if (w:=S[q*4+d])>=0 and not o>>w&1:v.append(q|w<<5|(1024 if not k and C[s]>>w&1 else 0))
 return v
def E(B,W,K,s):
 a=p=n=0
 for X,g in((B,1),(W,-1)):
  while X:
   l=X&-X;q=l.bit_length()-1;X^=l;n+=1;z=q if g>0 else 31-q
   if K>>q&1:a+=g*135;p+=g*KT[z]
   else:a+=g*100;p+=g*MT[z]
 x=a+p+a*(24-n)//96;return x if s==0 else -x
def M2(B,W,K,s,z,m):
 f=m&31;t=m>>5&31;c=m>>11
 if s==0:B=B^1<<f|1<<t;W&=~c
 else:W=W^1<<f|1<<t;B&=~c
 K&=~c
 if K>>f&1:K=K^1<<f|1<<t
 elif m>>10&1:K|=1<<t
 return B,W,K,s^1,0 if c else z+1
def O(v,t,K,s,p):
 def k(m):
  if m==t:return 1<<30
  c=m>>11
  if c:return 1<<24|100*c.bit_count()+35*(c&K).bit_count()|(m>>10&1)<<6
  if m>>10&1:return 1<<20
  if m==Y[p*2]:return 1<<19
  if m==Y[p*2+1]:return 1<<19-1
  return H[s*1024+(m&1023)]
 v.sort(key=k,reverse=True)
def X(B,W,K,s,z,l,d,a,b,p):
 N[0]+=1
 if N[0]>=N[1]:raise A
 if z>=40 or l<=0:return 0
 v=G(B,W,K,s)
 if not v:return -M+p
 c=v[0]>>11
 if p>=96 or d<=0 and not c:return E(B,W,K,s)
 y=B|W<<32|K<<64|s<<96|z<<97|l<<104
 e=T.get(y);t=-1
 if e:
  t=e[3]
  if e[0]>=d:
   r=e[1];r+=p if r<-M+200 else -p if r>M-200 else 0
   if e[2]==1 or e[2]==2 and r>=b or e[2]==3 and r<=a:return r
 O(v,t,K,s,p);a0=a;w=-M-1;g=v[0]
 for m in v:
  B2,W2,K2,s2,z2=M2(B,W,K,s,z,m)
  r=-X(B2,W2,K2,s2,z2,l-1,d-1,-b,-a,p+1)
  if r>w:w=r;g=m
  if r>a:a=r
  if a>=b:
   if not m>>11 and not m>>10&1:
    if Y[p*2]!=m:Y[p*2+1]=Y[p*2];Y[p*2]=m
    H[s*1024+(m&1023)]+=d*d+1
   break
 q=w+p if w>M-200 else w-p if w<-M+200 else w
 if len(T)>3e5:T.clear()
 T[y]=(d,q,3 if w<=a0 else 2 if w>=b else 1,g)
 return w
def R(B,W,K,s,z,l,v):
 if len(v)==1:return v[0]
 O(v,-1,K,s,0);c=[0]*len(v);b=v[0]
 for d in range(1,13):
  N[0]=0;N[1]=1e9 if d==1 else 1e4;a=-M-1
  try:
   for i,m in enumerate(v):
    B2,W2,K2,s2,z2=M2(B,W,K,s,z,m)
    r=-X(B2,W2,K2,s2,z2,l-1,d-1,-M-1,-a,1)
    c[i]=r
    if r>a:a=r
  except A:break
  o=sorted(range(len(v)),key=lambda i:-c[i])
  c=[c[i] for i in o];v=[v[i] for i in o];b=v[0]
  if c[0]>=M-96:break
 return b
def P(t):
 u=t.split();B=W=K=0
 for i,h in enumerate(u[0]):
  if h in 'bB':B|=1<<i
  elif h in 'wW':W|=1<<i
  if h.isupper():K|=1<<i
 return B,W,K,0 if u[1]=='b' else 1,int(u[2])
def Q(n):return int(n[1])*4-4+(ord(n[0])-97>>1)
def F(l,f,t,c):
 for m in l:
  q=[m[i:i+2] for i in range(0,len(m),2)]
  if Q(q[0])!=f or Q(q[-1])!=t:continue
  x=sum(1<<Q(chr((ord(a[0])+ord(b[0]))//2)+chr((ord(a[1])+ord(b[1]))//2)) for a,b in zip(q,q[1:]) if abs(int(a[1])-int(b[1]))==2)
  if x==c:return m
 return l[0]
u=os.environ["MAKEFUN_ENV_URL"];i=u.rfind(":");h=http.client.HTTPConnection(u[7:i],int(u[i+1:]),timeout=9)
def Z(p,y):
 h.request("POST",p,json.dumps(y));r=h.getresponse();return r.status,json.loads(r.read())
while 1:
 _,g=Z("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s,z=P(g["position"]);v=G(B,W,K,s)
  m=R(B,W,K,s,z,400-g["plies"],v);lm=g["legal_moves"];gn=g["game"]
  x=F(lm,m&31,m>>5&31,m>>11)
  st,g=Z("/move",{"game":gn,"move":x})
  if st>=400:st,g=Z("/move",{"game":gn,"move":lm[0]})
