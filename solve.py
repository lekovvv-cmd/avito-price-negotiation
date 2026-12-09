from peek import *
import numpy as np, math
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.ensemble import HistGradientBoostingClassifier
from scipy.sparse import hstack
from sklearn.preprocessing import StandardScaler
from sklearn.base import clone
from threadpoolctl import threadpool_limits
import pickle
threadpool_limits(3)
tr=load('train')
def tokenize(s):
 return list(re.finditer(r'\d+|[^\W\d_]+|\s+|.',s,re.S))
def shape(s):
 return '#' if s.isdigit() else (' ' if s.isspace() else s.lower())
trie={}
for _,v,ms,t in tr:
 if t=='NONE':continue
 k=trie
 for g in tokenize(t.strip()):
  k=k.setdefault(shape(g[0]),{})
 k['!END']=k.get('!END',0)+1
extra='один одна одну двух два две три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто сто двести триста четыреста пятьсот шестьсот семьсот восемьсот девятьсот тысяча тысячу тысячи тысяч тыщи лям ляма миллионов миллиона миллион сотку сотка сотен полтора полторы полтос полтинник'.split()
for word in extra:trie.setdefault(word,{}).setdefault('!END',0)
anywords=set(extra)|{'рублей','тыс','руб','рубля','тыщ','млн'}
def normalized(s):
 return re.sub(r'\d+(?:[.,]\d+)*','0',re.sub(r'<[^<>]{1,60}>|\\u[0-9a-fA-F]{4}', ' ',s.lower())).strip()
def cand(s):
 tok=tokenize(s)
 hidden=[(x.start(),x.end()) for x in re.finditer(r'<[^<>]{1,80}>|\\u[\da-fA-F]{4}',s)]
 for i,g in enumerate(tok):
  key=shape(g[0])
  if key not in trie or any(a<=g.start()<b for a,b in hidden): continue
  k=trie; opts=[]
  for j in range(i,min(i+22,len(tok))):
   keyj=shape(tok[j][0])
   if keyj not in k:break
   k=k[keyj]
   if '!END' in k:opts.append((tok[j].end(),k['!END']))
  if key in anywords:
   j=i+1
   while j+1<len(tok) and tok[j][0].isspace() and shape(tok[j+1][0]) in anywords:
    j+=2
    if not any(o[0]==tok[j-1].end() for o in opts):opts.append((tok[j-1].end(),0))
  if opts:yield g.start(),g.end(),sorted(opts)
def groups(s):
 return sorted(set(re.findall(r'[а-яёa-z]+',s.lower())))
def calc(ds):
 X=[]; texts=[[],[],[],[]]; y=[]; by=[]; bfeat=[]; yb=[]; cdata=[]; rec=[]
 for n,(cid,v,ms,t) in enumerate(ds):
  buf=[]
  for mi,m in enumerate(ms):
   if m['side']:continue
   s=m['text']
   for a,b,opts in cand(s):buf.append((mi,s,a,b,opts))
  for idx,(mi,s,a,b,opts) in enumerate(buf):
   before=s[:a]; after=s[b:]; end=opts[-1][0]
   raw=s[a:b]; word=not raw.isdigit()
   seg=s[a:end]
   left=normalized(before); right=normalized(s[end:]); ns=normalized(s)
   prev=normalized(ms[mi-1]['text']) if mi else ''
   nex=normalized(ms[mi+1]['text']) if mi+1<len(ms) else ''
   sell=next((normalized(m['text']) for m in ms[mi+1:] if m['side']), '')
   rem=s[end:].lower()
   num=int(raw) if raw.isdigit() and len(raw)<15 else 0
   ctxt=' '.join((left[-45:],' ЦЦ ',right[:45]))
   texts[0].append(ctxt)
   texts[1].append((left[-180:]+' ЦЕНА '+right[:180]))
   texts[2].append((sell[:160] if sell else 'пусто'))
   texts[3].append(prev[-130:]+' ОТВЕТ '+nex[:130])
   rank=len(buf); q=idx
   fx=[['Goods','Services','Transport','Realty'].index(v),len(ms),mi,mi/max(1,len(ms)-1),len(s),len(before),len(after),len(left.split()),len(right.split()),len(raw),num,math.log1p(num),num%10==0,num%100==0,word,len(opts),len(seg),end-b,idx,rank,idx/max(1,rank-1),len(prev),len(nex),len(sell),prev.endswith('?'),int(s[end:end+1]=='?'),int('?' in s),int('<VOICE>' in s),sum(not u['side'] for u in ms),int(seg!=raw),int(s[a-1:a] in ('-', '–','—')),int(s[b:b+1] in ('-','–','—')),int(s[a-1:a]==':'),int(s[b:b+1]==':'),int(a>0 and s[a-1].isalnum()),int(b<len(s) and s[b].isalpha()),int(bool(re.search(r'бюджет|рассчитыва|максимум|потолок',left[-75:]))),int(bool(re.search(r'(за|до|по)\s*$',before.lower()))),int(bool(re.search(r'заб[еи]р|отда|отдо|возьм|готов|продад|уступ|предло|куп[ил]|рассмотр',ctxt))),int(bool(re.search(r'руб|₽|тыс|млн|миллион|\dк\b',seg.lower()))),len([1 for mm,*_ in buf if mm==mi]),raw in sell,raw in prev]
   X.append(fx); by.append(n)
   correct=[s[a:e]==t for e,_ in opts]
   y.append(any(correct)); loc=len(X)-1; rec.append((n,mi,a,raw))
   for j,(e,freq) in enumerate(opts):
    frag=s[a:e]; nextchar=s[e:e+1]
    bf=[len(opts),j,len(frag),e-b,end-e,math.log1p(freq),e==end,j==0,frag.endswith('.'),frag.endswith(','), frag[-1:].isdigit(),frag[-1:].isalpha(),nextchar.isalpha(),nextchar.isdigit(),nextchar in ('.',','),bool(re.search(r'\d\s+\d{1,2}(?:\D|$)',frag)),bool(re.search(r'\d\s+\d{3}\b',frag)), nextchar.isspace(), bool(re.search(r'[-:/]',frag)), bool(re.search(r'руб|₽|т[ы.]|млн|мл|лям|миллион',frag.lower())),num,word,fx[0],bool(re.match(r'\s+\d{3}\b',s[e:])),bool(re.match(r'\s+[А-ЯЁ]',s[e:])),e==len(s),bool(re.search(r'[a-zа-я]',frag.lower())), bool(re.search(r'\d\s+\d',frag)),bool(re.search(r'[.,]\d',frag)),int(bool(re.match(r'\s*[дт]\.',s[e:],re.I))), len(raw),int(raw=='0')]
    bfeat.append(bf);yb.append(correct[j]);cdata.append((loc,frag))
 return dict(X=np.array(X,dtype=np.float32),texts=texts,y=np.array(y),by=np.array(by),B=np.array(bfeat,dtype=np.float32),yb=np.array(yb),cd=cdata,rec=rec)
def run(tr,ev,train,evald):
 y=train['y']; by=train['by']; xall=[]; xev=[]
 for i,corpus in enumerate(train['texts']):
  tf=TfidfVectorizer(analyzer='char',ngram_range=(2,5),min_df=3,sublinear_tf=True,max_features=90000,dtype=np.float32)
  xt=tf.fit_transform(corpus); xe=tf.transform(evald['texts'][i])
  clf=LogisticRegression(solver='liblinear',C=6,max_iter=150)
  oof=np.empty(len(y))
  for a,b in GroupKFold(4).split(y,y,by):
   clf.fit(xt[a],y[a]);oof[b]=clf.decision_function(xt[b])
  clf.fit(xt,y)
  xall.append(oof);xev.append(clf.decision_function(xe))
 X=np.column_stack([train['X']]+xall);Xe=np.column_stack([evald['X']]+xev)
 model=HistGradientBoostingClassifier(max_iter=185,l2_regularization=7,max_leaf_nodes=19,random_state=17)
 model.fit(X,y); p=model.predict_proba(Xe)[:,1]
 loc=np.array([i for i,f in train['cd']])
 ok=y[loc]
 model=HistGradientBoostingClassifier(max_iter=120,l2_regularization=2,max_leaf_nodes=12,random_state=20)
 model.fit(train['B'][ok],train['yb'][ok]); bp=model.predict_proba(evald['B'])[:,1]
 res=[[] for _ in ev]
 best={}
 for (loc,frag),prob in zip(evald['cd'],bp):
  if loc not in best or prob>best[loc][0]:best[loc]=(prob,frag)
 for loc,(pbound,frag) in best.items():
  n,mi,a,raw=evald['rec'][loc]; res[n].append((p[loc]*(.75+.25*pbound),frag,mi,a))
 for r in res:r.sort(reverse=True)
 return res
def measure(ds,res,cut):
 by=defaultdict(Counter)
 for (_,v,m,t),r in zip(ds,res):
  pred=r[0][1] if r and r[0][0]>=cut else 'NONE'
  by[v].update({'p':pred!='NONE','t':t!='NONE','c':t==pred!='NONE'})
 return {v:round(2*c['c']/(c['p']+c['t']),4) for v,c in by.items()}
if __name__=='__main__':
 va=load('val'); te=load('test'); ev=va+te
 print('preparing',flush=True)
 trd=calc(tr);evd=calc(ev)
 print('model',trd['X'].shape,flush=True)
 res=run(tr,ev,trd,evd);pickle.dump(res,open('res.pkl','wb'))
 for c in [.25,.35,.45,.5,.55,.65]:print(c,measure(va,res,c))
