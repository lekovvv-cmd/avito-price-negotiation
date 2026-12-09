import json,csv,zipfile,glob,re,random,collections
from collections import Counter,defaultdict
z=zipfile.ZipFile(glob.glob('upload/*.zip')[0])
def load(split):
 import io
 return [(r['chat_id'],r['vertical'],json.loads(r['payload']),r.get('target','?')) for r in csv.DictReader(io.TextIOWrapper(z.open(split+'.csv'),encoding='utf-8-sig'))]
if __name__=='__main__':
 for split in ['train','val','test']:
  ds=load(split)
  print(split,Counter((v,t!='NONE') for _,v,m,t in ds))
  if split=='train':
   print(Counter(re.sub(r'\d+', '#',t) for _,v,m,t in ds if t!='NONE').most_common(130))
  for _,v,m,t in random.Random(42).sample(ds,8):
   print(v,'|',t,'|', ' '.join(('S:' if a['side'] else 'B:')+a['text'] for a in m)[:650])
