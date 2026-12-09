from rev import *
import os
with open('answer.csv',newline='',encoding='utf-8') as fp:
 rd=csv.DictReader(fp)
 assert rd.fieldnames==['chat_id','target_price']
 source=list(rd)
base=[r['target_price'] for r in source]
assert len(source)==len(te)==len(set(r['chat_id'] for r in source))==3349
assert [r['chat_id'] for r in source]==[x[0] for x in te]
def check(ds,preds):
 for (_,v,ms,_),f in zip(ds,preds):
  assert f and f==f.strip() and (f=='NONE' or any(not m['side'] and f in m['text'] for m in ms))
check(te,base)
def lines(i,allmsg=False):
 ms=te[i][2]; out=[]
 for m in ms:
  t=re.sub(r'<[^<>]+>|\\u[0-9a-fA-F]{4}','',m['text'])
  if allmsg:
   if not t.strip():continue
  elif m['side'] or not re.search(r'\d|сот|тыс|миллион|полтор|\bлям',t,re.I):continue
  out.append(('S ' if m['side'] else 'B ')+clip(t,240))
 return ' / '.join(out)
if __name__=='__main__':
 print(os.listxattr('answer.csv'))
 for i,(_,v,ms,t) in enumerate(te):
  if v!=sys.argv[1] or base[i]=='NONE':continue
  print(i,base[i],'|',lines(i)[:420])
