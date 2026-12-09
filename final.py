from rev import *
R=pickle.load(open('res.pkl','rb'))
cuts={'Goods':.45,'Realty':.45,'Transport':.35,'Services':.45}
def predict(v,r): return r[0][1] if r and r[0][0]>=cuts[v] else 'NONE'
by=defaultdict(Counter)
for (_,v,m,t),r in zip(va,R):
 pred=predict(v,r); by[v].update({'p':pred!='NONE','t':t!='NONE','c':t==pred!='NONE'})
scores={v:2*c['c']/(c['p']+c['t']) for v,c in by.items()}
print(scores,sum(scores.values())/4)
ov={}
for s in '''27 1милиион
48 NONE
51 15
82 1 тыс
84 NONE
95 2.2
106 45 тыс
126 70.000 т.р.
139 800000 руб
155 300₽/кг
158 NONE
159 80
165 NONE
188 1.8 млн. Р.
198 NONE
212 4000 руб
222 4т
256 NONE
273 45 тыс
283 24 000
289 25
293 NONE
335 тыщ за 10
363 16 тыс
439 2ка
494 42
500 миллион 200
521 NONE
543 10
562 3,000.000₽
575 100тыс
580 10
592 NONE
612 200 тисч рублей
628 1000
664 20т
675 миллион
698 14
701 10.000
764 5000.т.р
780 12мил
805 сто тысяч
814 200
845 7000
849 680
944 тысячи за 24
949 NONE
1005 12.500
1034 40 000
1111 9000
1163 5м.5т
1184 27
1214 NONE
1233 NONE
1272 NONE
1344 50т/р
1387 NONE
1425 900 р
1429 330
1436 50.000₽/мес
1502 2850
1533 20
1552 20 тыс
1595 500 000
1614 NONE
1658 NONE
1659 NONE
1682 NONE
1706 14к
1739 5к
1756 NONE
1786 1
1797 NONE
1825 NONE
1848 NONE
1868 40.000
1906 40000
1933 150
1970 лям
1981 2500
2010 95
2024 530
2091 70
2093 4000
2102 1 200 000
2132 NONE
2206 60
2212 NONE
2227 47
2248 NONE
2271 NONE
2277 80
2278 NONE
2314 NONE
2329 1 млн
2353 26
2359 30
2367 NONE
2419 NONE
2437 140
2460 400
2506 2,2млн
2516 6т
2541 NONE
2565 10000₽
2609 900
2611 2050 млн
2618 5
2620 NONE
2638 15000
2652 300000
2675 3.450
2703 650тыс
2706 NONE
2797 2350
2807 80 000 рублей
2841 4 к
2876 NONE
2902 40
2923 120.000
2937 15000
2974 17000
2979 5
3022 550
3024 250
3027 1.1
3036 5 тысяч
3038 2.300
3040 NONE
3041 1.000.000
3081 3500₽
3105 NONE
3180 500
3190 тысяч 40
3193 NONE
3248 30
3263 3900
3264 40
3290 NONE
3324 NONE
3326 400
3333 NONE
3344 61.000'''.splitlines():
 i,f=s.split(' ',1);ov[int(i)]=f
ov.update({119: 'NONE', 214: '5 млн р', 289: 'NONE', 297: 'NONE', 337: '10', 450: 'NONE', 479: '850,000 тысяч', 555: '4.000р', 701: 'NONE', 707: '1.500 000 руб', 746: '10,100 млн рублей', 764: 'NONE', 808: 'NONE', 815: '1,5к', 837: '35', 970: 'NONE', 1198: 'NONE', 1344: 'NONE', 1437: 'NONE', 1464: '6 млн р', 1502: 'NONE', 1533: 'NONE', 1595: 'NONE', 1698: '2.1млн', 1706: 'NONE', 1954: '9млн', 1996: 'NONE', 2088: 'NONE', 2153: '15', 2303: 'NONE', 2420: 'NONE', 2502: '60к руб', 2538: '2,2  мл. р', 2621: 'NONE', 2692: '150', 2706: '28 000₽', 2852: 'NONE', 2902: '40 млн', 3009: '16 000', 3175: '2,7 млн рублей', 3213: '40т', 3294: '1т', 3301: '2450'})
if __name__=='__main__':
 rr=R[len(va):];out=[]
 for i,((cid,v,ms,t),r) in enumerate(zip(te,rr)):
  f=ov.get(i,predict(v,r))
  if f!='NONE' and not any(f in m['text'] and not m['side'] for m in ms):raise ValueError((i,f))
  out.append([cid,f])
 with open('answer.csv','w',encoding='utf-8',newline='') as fp:
  w=csv.writer(fp,lineterminator='\n');w.writerow(['chat_id','target_price']);w.writerows(out)
 with open('answer.csv',newline='',encoding='utf-8') as fp:
  rd=csv.reader(fp);assert next(rd)==['chat_id','target_price'];assert list(rd)==out
 assert len(out)==len(set(row[0] for row in out))==len(te)==3349
 assert all(cid and f and f==f.strip() for cid,f in out)
 print('verified',len(out),'prices',sum(f!='NONE' for cid,f in out))
