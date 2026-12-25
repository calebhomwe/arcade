"""Puts pictures side by side: sheet.py out.png height name name ..."""
import sys
from PIL import Image
D=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'shots','')
o,h,fs=sys.argv[1],int(sys.argv[2]),sys.argv[3:]
ims=[]
for f in fs:
    try: ims.append(Image.open(D+f+'.png').convert('RGB'))
    except Exception as e: print('missing',f)
ims=[i.resize((int(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
mw=int(1900);rows=[[]];x=0
for i in ims:
    if x+i.width>mw and rows[-1]: rows.append([]);x=0
    rows[-1].append(i);x+=i.width+8
W=max(sum(i.width+8 for i in r) for r in rows);out=Image.new('RGB',(W,(h+8)*len(rows)),'white');y=0
for r in rows:
    x=0
    for i in r: out.paste(i,(x,y));x+=i.width+8
    y+=h+8
out.save(o);print(out.size)
