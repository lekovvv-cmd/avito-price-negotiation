from peek import *
import pickle,sys
va=load('val'); te=load('test')
def clip(s,n=190):return re.sub(r'\s+',' ',s)[:n]
def snippet(m):
 return ' / '.join(clip(a['text'],145) for a in m if not a['side'] and re.search(r'\d|тыс|лям|миллион|сот|руб|полт|пят|шест|двадц|торг|заберу',re.sub(r'<[^<>]+>|\\u[0-9a-fA-F]{4}','',a['text']),re.I))
def show(ds,i,r):
 _,v,m,t=ds[i]; s=r[0][0] if r else 0
 if r:
  _,frag,mi,a=r[0]
  st=m[mi]['text']
  around=clip(st[max(0,a-80):a+len(frag)+95],200)
 else: around=clip(snippet(m))
 print(i,v,round(s,2),r[0][1] if r else '-',t,'|',around)
if __name__=='__main__':
 rs=pickle.load(open('res.pkl','rb'))
 typ,v,lo,hi=sys.argv[1:5]
 ds,rs=(va,rs[:len(va)]) if typ=='v' else (te,rs[len(va):])
 for i,(_,vv,m,t) in enumerate(ds):
  r=rs[i]; p=r[0][0] if r else 0
  if vv==v and float(lo)<=p<float(hi) and (typ!='v' or (r[0][1] if p>=.4 else 'NONE')!=t):show(ds,i,r)
