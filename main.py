import os,json,urllib.request as R
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18080')
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
def nm(q):
 r=q>>2;return 'abcdefgh'[(q&3)*2+(r&1)]+str(r+1)
DT=((0,1),(2,3),(0,1,2,3),(0,1,2,3))
def jf(q,oc,fo,kg,pa,cp,s,jp):
 a=0
 for d in DT[s+2*kg]:
  m=S[q*4+d];l=J[q*4+d]
  if m>=0 and l>=0 and (fo>>m)&1 and not (oc>>l)&1:
   if not kg and (l>=28 if s==0 else l<4):jp.append((pa+(l,),cp|(1<<m)));a=1
   elif jf(l,oc^(1<<m)^(1<<q)|(1<<l),fo^(1<<m),kg,pa+(l,),cp|(1<<m),s,jp):a=1
   else:jp.append((pa+(l,),cp|(1<<m)));a=1
 return a
def gen(B,W,K,s):
 me=B if s==0 else W;fo=W if s==0 else B;oc=B|W;jp=[];st=[];ps=[]
 o=me
 while o:
  b=o&-o;q=b.bit_length()-1;o^=b;ps.append(q)
  jf(q,oc,fo,(K>>q)&1,(q,),0,s,jp)
 if jp:return jp
 for q in ps:
  kg=(K>>q)&1
  for d in DT[s+2*kg]:
   l=S[q*4+d]
   if l>=0 and not (oc>>l)&1:st.append(((q,l),0))
 return st
def ap(B,W,K,s,v):
 pa,cp=v;a=pa[0];z=pa[-1]
 if s==0:B=B^(1<<a)|(1<<z);W&=~cp
 else:W=W^(1<<a)|(1<<z);B&=~cp
 kg=(K>>a)&1;K&=~cp
 if kg:K^=1<<a
 if kg or (s==0 and z>=28) or (s==1 and z<4):K|=1<<z
 return B,W,K
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 v=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f==2 or f==6 else 4 if f==4 else 0
 MP[q]=100+v;KP[q]=124+3*(min(f,7-f)+min(r,7-r))
def ev(B,W,K,s):
 t=0;mt=0;p=0;o=B|W
 while o:
  b=o&-o;q=b.bit_length()-1;o^=b
  kg=(K>>q)&1;z=KP if kg else MP
  if (B>>q)&1:t+=z[q];mt+=130 if kg else 100
  else:t-=z[31-q];mt-=130 if kg else 100
  p+=1
 t+=int(mt*(24-p)/96)
 return t if s==0 else -t
T={};N=[0]
class X(Exception):pass
def sr(B,W,K,s,q,d,a,b,p):
 N[0]+=1
 if N[0]>20000:raise X
 if q>=40:return 0
 k=(B,W,K,s,q);e=T.get(k);tm=None
 if e:
  if e[0]>=d:
   v=e[1]
   if e[2]==0:return v
   if e[2]==1 and v>=b:return v
   if e[2]==2 and v<=a:return v
  tm=e[3]
 mv=gen(B,W,K,s)
 if not mv:return -10000+p
 ao=a
 bs=-10001
 if d<=0:
  st=ev(B,W,K,s)
  if st>=b:return st
  if st>a:a=st
  mv=[m for m in mv if m[1]]
  if not mv:return st
  mv.sort(key=lambda m:-m[1].bit_count());bs=st
 else:mv.sort(key=lambda m:(m!=tm,-m[1].bit_count()))
 for m in mv:
  B2,W2,K2=ap(B,W,K,s,m)
  v=-sr(B2,W2,K2,1-s,0 if m[1] else q+1,d-1,-b,-a,p+1)
  if v>bs:bs=v;tm=m
  if bs>a:a=bs
  if a>=b:break
 if abs(bs)<9000:
  if len(T)>200000:T.clear()
  T[k]=(d,bs,1 if bs>=b else 2 if bs<=ao else 0,tm)
 return bs
def bm(B,W,K,s,q):
 mv=gen(B,W,K,s)
 if len(mv)==1:return mv[0]
 N[0]=0;bs=mv[0]
 for d in range(1,13):
  try:
   sc=[]
   for m in mv:
    B2,W2,K2=ap(B,W,K,s,m)
    sc.append((-sr(B2,W2,K2,1-s,0 if m[1] else q+1,d-1,-10000,10000,1),m))
   sc.sort(key=lambda x:-x[0]);mv=[m for v,m in sc];bs=mv[0]
  except X:break
 return bs
def ps(t):
 t=t.split();bd=t[0];s=0 if t[1]=='b' else 1
 B=W=K=0
 for i,c in enumerate(bd):
  if c!='.':
   if c in 'bB':B|=1<<i
   else:W|=1<<i
   if c in 'BW':K|=1<<i
 return B,W,K,s,int(t[2])
def po(p,b):
 try:
  r=R.Request(U+p,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'},method='POST')
  with R.urlopen(r) as x:return json.load(x)
 except R.HTTPError:return {'status':'bad'}
g=po('/game',{})
while g.get('status')!='done':
 while g.get('status')=='your_move':
  B,W,K,s,qu=ps(g['position'])
  lm=g['legal_moves']
  try:mv=bm(B,W,K,s,qu)
  except Exception:mv=None
  ms=''.join(nm(x) for x in mv[0]) if mv else lm[0]
  if ms not in lm:ms=lm[0]
  r=po('/move',{'game':g['game'],'move':ms})
  if r.get('status')=='bad':
   r=po('/move',{'game':g['game'],'move':lm[0]})
   if r.get('status')=='bad':
    po('/resign',{'game':g['game']});g=po('/game',{});continue
  g=r
 g=po('/game',{})
