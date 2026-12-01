import os,re,json,time,urllib.request as u
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
S=lambda m:-len(m)
def rc(i):r=i//4;return r,i%4*2+(r%2==0)
def ix(r,c):return r*4+c//2 if(0<=r<8)&(0<=c<8)&((r+c)%2)else-1
def ds(p,s):return D if p*p==4 else D[2:]if s>0 else D[:2]
def jp(b,i,p,s):
 r,c=rc(i);o=[]
 for dr,dc in ds(p,s):
  m=ix(r+dr,c+dc);l=ix(r+2*dr,c+2*dc)
  if min(m,l)>=0 and b[m]*s<0 and not b[l]:
   if p*p==1 and l//4==7*(s>0):o.append([i,l]);continue
   n=b[:];n[i]=0;n[m]=0;n[l]=p;q=jp(n,l,p,s)
   o+=q and[[i]+x for x in q]or[[i,l]]
 return o
def gen(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   c+=jp(b,i,p,s)
   r,cc=rc(i)
   m+=[[i,j]for dr,dc in ds(p,s)if(j:=ix(r+dr,cc+dc))>=0 and not b[j]]
 return c or m
def ap(b,pa,s):
 n=b[:];p=n[pa[0]];n[pa[0]]=0
 for a,z in zip(pa,pa[1:]):
  ra,ca=rc(a);rb,cb=rc(z)
  if abs(ra-rb)==2:n[ix((ra+rb)//2,(ca+cb)//2)]=0
 l=pa[-1]
 if p*p==1 and l//4==7*(s>0):p=2*s
 n[l]=p;return n
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p:
   r,c=rc(i);q=p*p==1
   v+=p//abs(p)*(300-200*q+(7-r,r)[p>0]*8*q+6*(2<=c<=5)-8*(c%7==0)+10*(q and r==7*(p<0)))
 return v*s
TT={}
class TO(Exception):pass
def qs(b,s,a,be,dl):
 if time.time()>dl:raise TO
 a=max(a,ev(b,s))
 if a>=be:return be
 ms=[m for i,p in enumerate(b) if p*s>0 for m in jp(b,i,p,s)]
 ms.sort(key=S)
 for m in ms:
  v=-qs(ap(b,m,s),-s,-be,-a,dl)
  if v>=be:return be
  a=max(a,v)
 return a
def neg(b,s,dep,a,be,dl):
 if time.time()>dl:raise TO
 if dep==0:return qs(b,s,a,be,dl)
 k=(tuple(b),s,dep);e=TT.get(k)
 if e:
  f,v,bm=e
  if f==0:return v
  if f==1:a=max(a,v)
  else:be=min(be,v)
 ms=gen(b,s)
 if not ms:return -9999
 ms.sort(key=S)
 if e and e[2] in ms:ms.remove(e[2]);ms.insert(0,e[2])
 a0=a;bv=-9999;bm=ms[0]
 for m in ms:
  v=-neg(ap(b,m,s),-s,dep-1,-be,-a,dl)
  if v>bv:bv=v;bm=m
  a=max(a,v)
  if a>=be:break
 TT[k]=(0 if a0<bv<be else 1 if bv>=be else 2,bv,bm)
 return bv
def best(b,s,sec):
 dl=time.time()+sec;ms=gen(b,s)
 if not ms:return None
 ms.sort(key=S);bm=ms[0];d=1
 try:
  while 1:
   bv=a=-9999;cur=None
   for m in ms:
    v=-neg(ap(b,m,s),-s,d-1,-9999,-a,dl)
    if v>bv:bv=v;cur=m
    a=max(a,v)
   bm=cur;ms.remove(cur);ms.insert(0,cur);d+=1
 except TO:pass
 return bm
def nm(i):r,c=rc(i);return chr(97+c)+str(8-r)
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
FL=[2]
def parse(t):
 m=re.search(r'[.bBwW]{32}',t)
 if not m:return
 s=m.group(0)
 if FL[0]==2:FL[0]=s[0]in'wW'
 return [M[x]for x in(s[::-1]if FL[0]else s)]
def req(url,d=None):
 try:
  q=u.Request(url,d and json.dumps(d).encode(),{'Content-Type':'application/json'},method='POST'if d else'GET')
  with u.urlopen(q,timeout=10) as r:return r.read().decode()
 except Exception:return ''
def done(t):return bool(re.search(r'"winner": ?"[a-z]|"game_over": ?true|"status": ?"(finished|over|done)"',t))
def demo():
 b=[1]*12+[0]*8+[-1]*12;s=1
 for _ in range(400):
  ms=gen(b,s)
  if not ms:return print('winner',-s)
  p=best(b,s,.4)if s==1 else ms[int(time.time()*9)%len(ms)]
  print('-'.join(map(nm,p)));b=ap(b,p,s);s=-s
 print('draw')
def run():
 try:t=open(os.getenv('MAKEFUN_PROMPT_FILE','')).read()
 except Exception:t=''
 url=os.getenv('MAKEFUN_ENV_URL','')
 if not url:demo();return
 st,mv='/state','/move'
 for x in re.findall(r'/[\w/-]+',t):
  if 'state' in x:st=x
  elif 'move' in x:mv=x
 me=1
 m=re.search(r'(?:you (?:are|play)|your color is) (black|white)',t,re.I)
 if m:me=1 if m[1][0]=='b' else -1
 sec=1.5
 m=re.search(r'(\d+)\s*s\w*\s*(?:per|/)\s*move',t,re.I)
 if m:sec=min(float(m[1]),5)
 base=url.rstrip('/')
 for g in range(24):
  last=None
  for _ in range(600):
   raw=req(base+st)
   if done(raw):break
   c=re.search(r'"(you|your_\w+)": ?"(black|white)"',raw)
   if c:me=1 if c[2][0]=='b' else -1
   b=parse(raw)
   if b is None:time.sleep(.5);continue
   mine=me==1 if last is None else b!=last
   if not mine:last=b;time.sleep(.5);continue
   p=best(b,me,sec)
   if not p:break
   nb=ap(b,p,me);pa=list(map(nm,p))
   r=req(base+mv,{'path':pa,'move':'-'.join(pa)})
   last=nb
   if done(r):break
if __name__=='__main__':
 try:run()
 except Exception as e:print(e)
