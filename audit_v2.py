from audit import *
tr=load('train')
def norm(s):return ' '.join(re.sub(r'<[^<>]+>|\\u[0-9a-fA-F]{4}','',s).lower().split())
def side(ms,side):
 return ' / '.join(norm(m['text']) for m in ms if m['side']==side)
money=re.compile(r'\b(?:руб\w*|тыс\w*|бюджет\w*|максимум|потолок|цен[ауые]|скидк\w*|дешевле|дорого|торг\w*|отда\w*|предл[оа]\w*|деньг\w*|плат\w*|стоим\w*|поч[её]м|сколько сто\w*|рассчитыв\w*|крайн\w*|готов\w*|куп\w*|прода\w*|возьм\w*|наличк\w*|договори\w*|за|до)\b|[₽$]|\d[ктр]\b', re.I)
def summary(ms):
 o=[]
 for j,m in enumerate(ms):
  if m['side']:continue
  t=norm(m['text'])
  for g in re.finditer(r'\d[\d.,\xa0]*|\b(?:миллион|лям|сотк[ауы]|полторы|тысячу|две тысячи|пятьсот)\b',t):
   a,b=g.span()
   win=t[max(0,a-40):b+40]
   if money.search(win) or len(t)<50:
    if o and win in o[-1]:continue
    o.append(win)
 return ' // '.join(o)
if __name__=='__main__':
 for v,metric in [('Services',.747),('Realty',.920),('Transport',.933),('Goods',.945)]:
  p=sum(f!='NONE' and tt[1]==v for tt,f in zip(te,base))
  print(v,p,[(c,t) for t in range(int(.87*p),int(1.7*p)) for c in range(max(0,int(metric*(t+p)/2)-1),min(p,t,int(metric*(t+p)/2)+1)+1) if abs(2*c/(p+t)-metric)<.0005][:35])
 for ds in [va,tr]:
  for pattern in [r'хочу продать|хотел продать|не продам|отдам за|за \d+ отдам|интересует выкуп|продаю.{0,25}авто',r'сколько хотите|выкуп.{0,12}авто|ваша крайняя цена|сколько хотели бы|вы готовы продать|вы хотите за|готовы отдать|сколько за (?:не[ёе] |него )?хотите',r'другие предложили|мне предложили|мне предлагали|другие озвучили']:
   ds1=[(t,ms) for _,v,ms,t in ds if v=='Services' and re.search(pattern,side(ms,0 if not 'хотите' in pattern else 1))]
   print(pattern,len(ds1),Counter(t!='NONE' for t,ms in ds1))
   for t,ms in ds1[:5]:print(t,side(ms,0)[-190:])
