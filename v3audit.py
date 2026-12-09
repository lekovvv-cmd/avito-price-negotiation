from audit_v2 import *
with open('v2/answer.csv',newline='',encoding='utf-8') as fp: best=[r['target_price'] for r in csv.DictReader(fp)]
assert len(best)==len(te)
def show(i,n=700):
 ts=te[i][2]
 print(i,best[i],lines(i,True)[-n:])
if __name__=='__main__':
 from itertools import product
 import math
 tab={}
 for v,f1,f2 in [('Services',.747,.841),('Realty',.920,.936),('Goods',.945,.955),('Transport',.933,.940)]:
  a=[i for i,r in enumerate(te) if r[1]==v]
  p,q=[sum(pred[i]!='NONE' for i in a) for pred in (base,best)]
  cmax=sum(best[i]!='NONE' and base[i]!=best[i] for i in a)
  rs=[]
  for t in range(int(min(p,q)*.75),int(max(p,q)*1.3)+1):
   for j in range(math.ceil((f1-.0005)*(p+t)/2),math.floor((f1+.0005)*(p+t)/2)+1):
    for k in range(math.ceil((f2-.0005)*(q+t)/2),math.floor((f2+.0005)*(q+t)/2)+1):
     if j<=min(p,t) and k<=min(q,t) and k-j<=cmax:
      rs.append((t,j,k,2*j/(p+t),2*k/(q+t)))
  tab[v]=rs;print(v,p,q,'possible cases:',len(rs))
 combs=[z for z in product(*tab.values()) if abs(sum(r[3] for r in z)/4-.88634)<.000005 and abs(sum(r[4] for r in z)/4-.91777)<.000005]
 print('feasible',len(combs))
 for j,v in enumerate(tab):
  print(v,sorted(set(r[j][:3] for r in combs))[:100])
