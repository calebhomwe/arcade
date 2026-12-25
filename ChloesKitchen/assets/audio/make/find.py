import json, sys, re
M='/home/claude/work/chloe-sound/fsd/meta/'
cc0=json.load(open(M+'cc0.json'))
def find(pat, neg=None, lab=None, limit=60, width=150):
    r=re.compile(pat,re.I); n=re.compile(neg,re.I) if neg else None; l=re.compile(lab,re.I) if lab else None
    hits=[]
    for o in cc0:
        s=o['title']+' '+' '.join(o['tags']); full=s+' '+o['desc']
        if l and not l.search(o['labels']): continue
        inT=bool(r.search(s)); 
        if inT or r.search(o['desc']):
            if n and n.search(full): continue
            hits.append((0 if inT else 1,o))
    hits.sort(key=lambda x:x[0])
    print(f'### {pat}  [{len(hits)}]')
    for t,o in hits[:limit]:
        print(f"{o['id']:>7} {'T' if t==0 else 'd'} | {o['title'][:60]} | {o['user'][:18]} | {re.sub(r'<[^>]+>|\s+',' ',o['desc'])[:width]}")
    return hits
if __name__=='__main__':
    a=sys.argv[1:]
    find(a[0], a[1] if len(a)>1 and a[1] else None, a[2] if len(a)>2 and a[2] else None, int(a[3]) if len(a)>3 else 60)
