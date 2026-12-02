import json,os,sys,http.client,urllib.parse
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
U=urllib.parse.urlparse(E)
C=(http.client.HTTPSConnection(U.hostname,U.port or 443,timeout=30) if U.scheme=="https" else http.client.HTTPConnection(U.hostname,U.port or 80,timeout=30))
P=U.path.rstrip("/")
F="abcdefgh"
RC=[(i//4,(i%4)*2+i//4%2) for i in range(32)]
NB=[];JM=[]
for i in range(32):
 r,f=RC[i];nb=[];jm=[]
 for dr,dc in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+dc
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-a%2)//2;nb.append(j)
   c,d=r+2*dr,f+2*dc
   if 0<=c<8 and 0<=d<8:jm.append((j,c*4+(d-c%2)//2,dr))
 NB.append(nb);JM.append(jm)
BM=[];WM=[];BK=[];WK=[]
for i in range(32):
 r,f=RC[i];c=6 if 2<=f<=5 else 2 if f in(1,6) else 0
 BM.append(100+r*7+c+(10 if r==0 else 0))
 WM.append(100+(7-r)*7+c+(10 if r==7 else 0))
 BK.append(200+c);WK.append(200+c)
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=BM[i]
  elif p==2:t+=BK[i]
  elif p==-1:t-=WM[i]
  elif p==-2:t-=WK[i]
 return t
def jd(b,s,i,pa,out):
 g=0
 for m,l,dr in JM[i]:
  if b[m]*s<0 and not b[l] and (abs(b[i])==2 or dr==s):
   g=1;p=b[i];v=b[m];b[l]=p;b[i]=0;b[m]=0
   if abs(p)==1 and (l>27 if s>0 else l<4):b[l]=2*s;out.append(pa+[l])
   else:jd(b,s,l,pa+[l],out)
   b[i]=p;b[m]=v;b[l]=0
 if not g and len(pa)>1:out.append(pa)
def mv(b,s):
 cp=[]
 for i,p in enumerate(b):
  if p*s>0:jd(b,s,i,[i],cp)
 if cp:return cp
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j in NB[i]:
    if not b[j] and (abs(p)==2 or j//4-i//4==s):o.append([i,j])
 return o
def ap(b,pa):
 p=b[pa[0]];cp=[]
 for a,z in zip(pa,pa[1:]):
  ra,fa=RC[a];rz,fz=RC[z]
  if abs(rz-ra)==2:
   rm=(ra+rz)//2;fm=(fa+fz)//2;m=rm*4+(fm-rm%2)//2
   if b[m]:cp.append((m,b[m]));b[m]=0
 b[pa[0]]=0;q=p
 if abs(p)==1 and (pa[-1]>27 if p>0 else pa[-1]<4):q=2*(1 if p>0 else -1)
 b[pa[-1]]=q
 return cp,p
def un(b,pa,cp,p):
 b[pa[-1]]=0;b[pa[0]]=p
 for m,v in cp:b[m]=v
class AB(Exception):pass
N=[0];BD=16000;TT={}
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>BD:raise AB
 ms=mv(b,s)
 if not ms:return -99999+pl
 cp=abs(ms[0][1]//4-ms[0][0]//4)==2
 if d<=0 and not cp:return s*ev(b)
 if pl>80:return s*ev(b)
 k=(tuple(b),s);e=TT.get(k);tm=None
 if e and e[0]>=d:
  tm=e[3]
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>a:a=e[2]
  if e[1]==-1 and e[2]<be:be=e[2]
  if a>=be:return e[2]
 ms.sort(key=lambda m:(m!=tm,-len(m)))
 a0=a;bst=-10**9;bm=ms[0]
 for m in ms:
  c,p=ap(b,m);v=-sr(b,-s,d-1,-be,-a,pl+1);un(b,m,c,p)
  if v>bst:bst=v;bm=m
  if bst>a:a=bst
  if a>=be:break
 if abs(bst)<90000:TT[k]=(d,0 if a0<bst<be else (1 if bst>=be else -1),bst,bm)
 return bst
def th(b,s,lg):
 if len(lg)==1:return lg[0]
 N[0]=0;bst=lg[0];sv=list(b)
 try:
  for d in range(1,13):
   lg=[bst]+[m for m in lg if m!=bst];a=-10**9;bm=bst
   for m in lg:
    c,p=ap(b,m);v=-sr(b,-s,d-1,-10**9,10**9,1);un(b,m,c,p)
    if v>a:a=v;bm=m
   bst=bm
 except AB:b[:]=sv
 return bst
def ps(p,bo):
 try:
  C.request("POST",P+p,json.dumps(bo),{"Content-Type":"application/json"})
 except Exception:
  C.connect();C.request("POST",P+p,json.dumps(bo),{"Content-Type":"application/json"})
 r=C.getresponse();d=r.read()
 if r.status>=400:sys.exit(f"{p} {r.status} {d[:200]}")
 return json.loads(d)
def sq(n):
 r=int(n[1])-1;f=ord(n[0])-97;return r*4+(f-r%2)//2
def nm(i):
 r,f=RC[i];return F[f]+str(r+1)
def ch(g):
 q=g["position"].split();b=[0]*32
 mp={".":0,"b":1,"B":2,"w":-1,"W":-2}
 for i,y in enumerate(q[0]):b[i]=mp[y]
 s=1 if q[1]=="b" else -1
 lg=[[sq(x[i:i+2]) for i in range(0,len(x),2)] for x in g["legal_moves"]]
 return "".join(nm(i) for i in th(b,s,lg))
while True:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=ps("/move",{"game":g["game"],"move":ch(g)})
  print(g["game"],g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
