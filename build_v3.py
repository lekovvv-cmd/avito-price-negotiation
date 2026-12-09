from pathlib import Path
import csv
from collections import Counter
from v3audit import te, check

baseline = Path('v2/answer.csv')
dest = Path('v3/answer.csv')
with baseline.open(encoding='utf-8', newline='') as source:
    previous = list(csv.DictReader(source))
ids = [chat_id for chat_id, _, _, _ in te]
assert ids == [row['chat_id'] for row in previous]
changes = {}
if Path('manual_overrides_v3.csv').exists():
    with Path('manual_overrides_v3.csv').open(encoding='utf-8-sig', newline='') as fp:
        for row in csv.DictReader(fp):
            changes[int(row['test_row_index'])] = row['target_price']
predictions = [changes.get(i, row['target_price']) for i, row in enumerate(previous)]
check(te, predictions)
dest.parent.mkdir(exist_ok=True)
with dest.open('w', encoding='utf-8', newline='') as target:
    writer = csv.writer(target, lineterminator='\n')
    writer.writerow(['chat_id', 'target_price'])
    writer.writerows(zip(ids, predictions))
with dest.open(encoding='utf-8', newline='') as saved:
    header, *rows = csv.reader(saved, strict=True)
assert header == ['chat_id','target_price']
assert len(rows) == len(set(ids)) == len(ids) == 3349
assert all(len(row) == 2 for row in rows)
assert ids == [row[0] for row in rows]
assert predictions == [row[1] for row in rows]
assert all(previous[i]['target_price'] != predictions[i] for i in changes)
assert len(dest.read_bytes().splitlines()) == 3350
check(te, [row[1] for row in rows])
print('Changes', len(changes), Counter(te[i][1] for i in changes))
print('Records',len(rows),'leading zero IDs',sum(cid.startswith('0') for cid in ids))
print('Quoted decimal prices',sum(',' in v for v in predictions))
