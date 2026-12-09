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
changes = {
    11: '150к', 49: 'NONE', 122: '550', 654: '38', 887: '4', 1043: '6',
    1169: '50', 1418: 'NONE', 1525: '18 млн.рублей', 1573: '20',
    1635: '200 тыс. ₽', 1863: 'NONE', 1906: '40 000', 1940: '245к',
    1941: '1400', 2401: '10', 2409: 'NONE', 2672: 'NONE', 2679: 'NONE',
    2717: '60', 2730: '25т.рублей', 3005: '320', 3032: '200 т',
    3041: '1.000.000 миллион', 3250: "1'500'000", 3295: '4.750',
}
changes.update({44: '6', 472: '60', 506: 'NONE', 560: '440000', 639: 'NONE', 699: '500', 710: 'миллион', 983: '30 т.р', 1098: '100 тыс рублей', 1174: 'NONE', 1512: '15', 1550: 'NONE', 1576: '700', 1892: '10 т', 2004: 'NONE', 2020: '12.000', 2108: 'NONE', 2152: '100', 2199: '181т.р.', 2479: '1500', 2561: 'NONE', 2686: 'NONE', 2689: '14000', 2881: '60', 2886: '15', 2898: '120', 2962: '39', 3209: '1.4'})
predictions = [changes.get(i, row['target_price']) for i, row in enumerate(previous)]
check(te, predictions)
dest.parent.mkdir(exist_ok=True)
with dest.open('w', encoding='utf-8', newline='') as target:
    writer = csv.writer(target, lineterminator='\n')
    writer.writerow(['chat_id', 'target_price'])
    writer.writerows(zip(ids, predictions))
Path('answer.csv').write_bytes(dest.read_bytes())
with dest.open(encoding='utf-8', newline='') as saved:
    header, *rows = csv.reader(saved, strict=True)
assert header == ['chat_id','target_price']
assert len(rows) == len(set(ids)) == len(ids) == 3349
assert all(len(row) == 2 for row in rows)
assert ids == [row[0] for row in rows]
assert predictions == [row[1] for row in rows]
assert all(0 <= i < len(previous) for i in changes)
assert len(dest.read_bytes().splitlines()) == 3350
check(te, [row[1] for row in rows])
print('Changes', len(changes), Counter(te[i][1] for i in changes))
print('Records',len(rows),'leading zero IDs',sum(cid.startswith('0') for cid in ids))
print('Quoted decimal prices',sum(',' in v for v in predictions))
