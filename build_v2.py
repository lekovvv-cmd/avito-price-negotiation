from audit_v2 import *
from pathlib import Path
import io
fix={
 95:'2.1',119:'50000',173:'3.5',289:'25',425:"14' 000",681:'NONE',868:'8т.р',
 1115:'3х тыс. Руб.',1198:'250.000',1344:'50т/р',1437:'150',1458:'NONE',1471:'200к',
 1502:'2850',1533:'20',1561:'4500₽',1595:'500 000',1599:'800',1706:'14к',1737:'190',
 1797:'220000',1823:'400',1852:'180 тыс',1991:'2500',1996:'200000',
 1997:'1,3',2141:'NONE',2206:'NONE',2414:'NONE',2746:'NONE',2846:'NONE',
 2847:'3500',2852:'80',2882:'25тр',3139:'1 млн',3199:'30 000 руб',3305:'NONE'
}
result=[fix.get(i,v) for i,v in enumerate(base)]
check(te,result)
dest=Path('v2/answer.csv')
dest.parent.mkdir(exist_ok=True)
with dest.open('w',encoding='utf-8',newline='') as fp:
 w=csv.writer(fp,lineterminator='\n');w.writerow(('chat_id','target_price'));w.writerows((r[0],x) for r,x in zip(te,result))
raw=dest.read_bytes()
assert raw.splitlines()[0]==b'chat_id,target_price' and len(raw.splitlines())==3350
rows=list(csv.reader(io.StringIO(raw.decode('utf-8'),newline=''),strict=True))
assert all(len(row)==2 for row in rows) and len(rows)==len(te)+1
ids=[r[0] for r in rows[1:]]
assert len(set(ids))==3349 and ids==[r[0] for r in te]
check(te,[r[1] for r in rows[1:]])
assert [r[1] for r in rows[1:]]==result
print(dest.resolve(),sum(a!=b for a,b in zip(base,result)),Counter(te[i][1] for i in fix if base[i]!=result[i]))
