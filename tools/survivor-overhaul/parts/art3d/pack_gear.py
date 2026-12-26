"""Pack the pictures from gear_icons.py into one sheet. usage: python3 pack_gear.py PNG_DIR game/assets/looks/gear.webp parts/gear_atlas.json"""
import sys,glob,os,json,math
from PIL import Image
d,out,js=sys.argv[1:4]; N=sorted(os.path.basename(f)[:-4] for f in glob.glob(d+'/*.png')); C=12; R=math.ceil(len(N)/C); z=144
im=Image.new('RGBA',(C*z,R*z))
for i,n in enumerate(N): im.paste(Image.open(f'{d}/{n}.png').convert('RGBA'),(i%C*z,i//C*z))
im.save(out,quality=88,method=6,alpha_quality=90); json.dump(N,open(js,'w')); print(len(N),im.size,os.path.getsize(out))
