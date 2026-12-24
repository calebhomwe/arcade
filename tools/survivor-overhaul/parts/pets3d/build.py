#!/usr/bin/env python3
"""Join the parts into assets/pets/pet3d.js. usage: build.py [--dev out.js]   (--dev also hands out the inner workings as PET3D.DEV for the contact sheet)"""
import sys,os,glob
H=os.path.dirname(os.path.abspath(__file__));dev='--dev' in sys.argv
src=''.join(open(f,encoding='utf-8').read().rstrip()+'\n' for f in sorted(glob.glob(H+'/[0-9][0-9]_*.js')))
head="/* PET3D: real-time 3D pets for Survivor Wave. Joined from tools/survivor-overhaul/parts/pets3d by build.py: change the parts, not this file. How to use it: API.md */\n(function(){\n'use strict';\n"
tail="(typeof window!=='undefined'?window:globalThis).PET3D=typeof PET!=='undefined'?PET:{};\n"+("(typeof window!=='undefined'?window:globalThis).PET3D.DEV=DEV;\n" if dev else '')+"})();\n"
out=sys.argv[sys.argv.index('--dev')+1] if dev else H+'/../../../../upgraded/survivor-wave/assets/pets/pet3d.js'
open(out,'w',encoding='utf-8').write(head+src+tail);print(os.path.normpath(out),len(head+src+tail)//1024,'KB')
