# downloads CC0 clips of FSD50K by id (refuses anything that is not CC0 in the dataset's own metadata)
import json, sys, os, subprocess, concurrent.futures as cf
M='/home/claude/work/chloe-sound/fsd/meta/'; W='/home/claude/work/chloe-sound/fsd/wav/'
cc0={o['id']:o for o in json.load(open(M+'cc0.json'))}
B='https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/'
def get(i):
    if i not in cc0: return i,'NOT CC0'
    p=W+i+'.wav'
    if os.path.exists(p) and os.path.getsize(p)>1000: return i,'have'
    u=B+cc0[i]['split']+'/'+i+'.wav'
    r=subprocess.run(['curl','-sL','--connect-timeout','10','--speed-limit','2000','--speed-time','8','-m','90','--retry','5','--retry-all-errors','--retry-delay','1','-o',p,'-w','%{http_code}',u],capture_output=True,text=True)
    if r.stdout.strip()!='200' or not open(p,'rb').read(4)==b'RIFF':
        if os.path.exists(p): os.remove(p)
        return i,'FAIL '+r.stdout
    return i,'ok'
ids=[x for a in sys.argv[1:] for x in a.replace(',',' ').split()]
bad=[]
with cf.ThreadPoolExecutor(6) as ex:
    for i,s in ex.map(get,ids):
        if s not in('ok','have'): bad.append((i,s))
print('asked',len(ids),'bad',bad)
