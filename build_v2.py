from audit_v2 import *
from pathlib import Path
import io
fix={}
if Path('manual_overrides_v2.csv').exists():
 with Path('manual_overrides_v2.csv').open(encoding='utf-8-sig', newline='') as fp:
  for row in csv.DictReader(fp): fix[int(row['test_row_index'])]=row['target_price']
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
