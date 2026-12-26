"""PNG renders -> WebP in assets/pieces; prints trim boxes. python3 tools/pack.py RENDERDIR [SHEET.png]"""
import sys
from PIL import Image
box={}
for n in ['king','queen','rook','bishop','knight','pawn']:
    for c in 'wb':
        im=Image.open(f'{sys.argv[1]}/{c}_{n}.png').convert('RGBA')
        im.save(f'assets/pieces/{c}_{n}.webp',quality=90,method=6,alpha_quality=100)
    a=im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()
    box[n]={'x':a[0],'y':a[1],'w':a[2]-a[0],'h':a[3]-a[1]}
print(box)
if len(sys.argv)>2:
    L,D=(232,207,164),(140,96,62); K=box['king']['h']; foot0=max(v['y']+v['h'] for v in box.values())
    S=Image.new('RGB',(1200,4*220+100),(34,29,26))
    def tile(c,n,sz,bg):
        im=Image.open(f'assets/pieces/{c}_{n}.webp').convert('RGBA')
        k=sz*1.06/K; im=im.resize((round(256*k),)*2,Image.LANCZOS)
        lay=Image.new('RGBA',(sz*3,sz*3))
        lay.alpha_composite(im,(sz+(sz-im.width)//2,round(sz+sz*.96-foot0*k)))
        t=Image.new('RGBA',(sz,round(sz*1.1)),bg+(255,))
        t.alpha_composite(lay.crop((sz,sz-round(sz*.1),sz*2,sz*2)))
        return t.convert('RGB')
    for r,c in enumerate('wb'):
        for i,n in enumerate(box):
            for s,(a,b) in enumerate(((L,D),(D,L))):
                S.paste(tile(c,n,200,a if (i+r)%2==0 else b),(i*200,(r*2+s)*220))
            for s,bg in enumerate((L,D)):
                S.paste(tile(c,n,44,bg),(20+i*92+s*44+r*590,4*220+28))
    S.save(sys.argv[2])
