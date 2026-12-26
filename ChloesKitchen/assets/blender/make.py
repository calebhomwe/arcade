"""python make.py NAME [NAME...]   renders the named pictures (a name can end in * ).   python make.py --list"""
import sys, os, time, fnmatch, traceback, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
JOBS = {}
def pic(*names, **kw):
    def d(f): JOBS[names[0]] = (f, names, kw); return f
    return d
kit.pic = pic
for n in ('food', 'larder', 'dishes', 'dishes2', 'tools', 'scenes', 'people', 'icons', 'xmas', 'extra'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py')): importlib.import_module(n)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--list']: print('\n'.join(JOBS)); sys.exit()
    todo = [j for j in JOBS if any(fnmatch.fnmatch(j, x) for x in a)]
    miss = [x for x in a if not any(fnmatch.fnmatch(j, x) for j in JOBS)]
    if miss: print('unknown:', miss)
    T0 = time.time(); LIM = float(os.environ.get('ART_LIMIT', '1e9'))
    for j in todo:
        t = time.time()
        if t - T0 > LIM: print('LEFT', j, flush=True); continue
        try: kit.reset(); JOBS[j][0](); print(f'{j}: {time.time() - t:.1f}s', flush=True)
        except Exception: traceback.print_exc(); print('FAILED', j, flush=True)
