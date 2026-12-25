import json, csv, collections, sys
M='/home/claude/work/chloe-sound/fsd/meta/'
out=[]
for sp in ('dev','eval'):
    info=json.load(open(M+f'{sp}_clips_info_FSD50K.json'))
    lab={r['fname']:r for r in csv.DictReader(open(M+f'{sp}.csv'))}
    for k,v in info.items():
        L=lab.get(k,{})
        out.append(dict(id=k,split=sp,labels=L.get('labels',''),title=v.get('title',''),desc=v.get('description',''),tags=v.get('tags',[]),lic=v.get('license',''),user=v.get('uploader','')))
c=collections.Counter(o['lic'] for o in out); print(c)
cc0=[o for o in out if 'publicdomain/zero' in o['lic']]
json.dump(cc0,open(M+'cc0.json','w'))
print(len(out),len(cc0))
lc=collections.Counter()
for o in cc0:
    for l in o['labels'].split(','): lc[l]+=1
print(lc.most_common(250))
