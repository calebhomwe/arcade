#!/usr/bin/env python3
"""ic/i_<hex>.png -> icons3d.ttf (sbix colour font, family SVI: every emoji the game prints) and ic/l_*.png -> loot.webp/json. Usage: pack_icons.py ic outdir"""
import sys,glob,io,os,json
from PIL import Image,ImageFilter
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.sbixStrike import Strike
from fontTools.ttLib.tables.sbixGlyph import Glyph as SG
from fontTools.pens.ttGlyphPen import TTGlyphPen
src,out=sys.argv[1:3]; INK=(20,24,54)
def edge(im,w=5):
    a=im.split()[3].filter(ImageFilter.MaxFilter(w)).filter(ImageFilter.GaussianBlur(.6)); o=Image.new('RGBA',im.size,INK+(0,)); o.putalpha(a); o.alpha_composite(im); return o
fs=sorted(glob.glob(src+'/i_*.png')); names=['.notdef','space','vs']; cmap={0x20:'space',0xFE0F:'vs'}; png={}
for f in fs:
    h=int(os.path.basename(f)[2:-4],16); n='u%X'%h; names.append(n); cmap[h]=n
    im=Image.new('RGBA',(136,136)); im.paste(Image.open(f).convert('RGBA'),(4,4)); im=edge(im).quantize(255,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE); b=io.BytesIO(); im.save(b,'PNG',optimize=len(fs)<200); png[n]=b.getvalue()
U=1024;A=1210
def g(n):
    p=TTGlyphPen(None)
    if n in png: p.moveTo((0,0)); p.lineTo((A,U)); p.closePath()
    return p.glyph()
fb=FontBuilder(U,isTTF=True); fb.setupGlyphOrder(names); fb.setupCharacterMap(cmap); fb.setupGlyf({n:g(n) for n in names}); fb.setupHorizontalMetrics({n:(A if n in png else 0 if n=='vs' else 300,0) for n in names})
fb.setupHorizontalHeader(ascent=950,descent=-250); fb.setupNameTable(dict(familyName='SVI',styleName='Regular')); fb.setupOS2(sTypoAscender=950,sTypoDescender=-250,usWinAscent=950,usWinDescent=250); fb.setupPost()
t=newTable('sbix'); t.version=1; t.flags=1; t.strikes={}; st=Strike(ppem=115,resolution=72); t.numStrikes=1
for n in names: st.glyphs[n]=SG(glyphName=n,graphicType='png ',imageData=png[n],originOffsetX=0,originOffsetY=-24) if n in png else SG(glyphName=n)
t.strikes[115]=st; fb.font['sbix']=t; fb.font.save(out+'/icons3d.ttf'); print('font',os.path.getsize(out+'/icons3d.ttf')//1024,'KB',len(png))
it=[(os.path.basename(f)[2:-4],edge(Image.open(f).convert('RGBA'))) for f in sorted(glob.glob(src+'/l_*.png'))]; W=sum(i.width+2 for _,i in it); L=Image.new('RGBA',(W,max(i.height for _,i in it))); x=0; J={}
for n,i in it: L.paste(i,(x,0)); J[n]=[x,0,i.width,i.height]; x+=i.width+2
L.save(out+'/loot.webp',quality=88,method=6); json.dump(J,open(out+'/loot.json','w'),separators=(',',':')); print('loot',L.size,os.path.getsize(out+'/loot.webp')//1024,'KB'); print(json.dumps(J,separators=(',',':')))
