#!/usr/bin/env python3
"""Builds share pages (Open Graph) for every product: p/<img>.html + p/og/<img>.jpg.
Run from the repo root after any change to CATS in index.html:  python3 _tools/build_share.py"""
import json, re, subprocess, html, os, datetime
from PIL import Image, ImageFilter
SITE='https://zitzerobjects.github.io/'
src=open('index.html',encoding='utf-8').read()
js=src[src.index('const PHONE='):src.index('const DIMS=')]
js=re.sub(r'const (\w+)=', r'var \1=', js)
data=json.loads(subprocess.check_output(['node','-e',js+';console.log(JSON.stringify(CATS.map(c=>({id:c.id,name:c.name,note:c.note||"",items:c.items.map(i=>({n:i.n,p:i.p,img:i.img,sub:i.sub||"",from:i.from||"",build:i.build||""}))}))))']))
today=datetime.date.today().isoformat()
os.makedirs('p/og',exist_ok=True)
keep=set()
def og(img,soon):
    im=Image.open(f'img/{img}.webp').convert('RGB'); W,H=1200,630
    bg=im.copy(); s=max(W/bg.width,H/bg.height); bg=bg.resize((round(bg.width*s),round(bg.height*s)))
    bg=bg.crop(((bg.width-W)//2,(bg.height-H)//2,(bg.width-W)//2+W,(bg.height-H)//2+H)).filter(ImageFilter.GaussianBlur(40))
    s=min(W/im.width,H/im.height); fg=im.resize((round(im.width*s),round(im.height*s)))
    bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2))
    if soon: bg=bg.filter(ImageFilter.GaussianBlur(18))
    bg.save(f'p/og/{img}.jpg',quality=82,optimize=True)
for c in data:
    for it in c['items']:
        soon=bool(it['from']) and it['from']>today
        img=it['img']; keep.add(img); og(img,soon)
        if c['id']=='lighters': it['n']='לייטרס '+it['n']
        title=f"{it['n']} · {'בקרוב' if soon else str(it['p'])+' ₪'}"
        desc=it['sub'] or c['note'] or 'אובג׳קטס מודפסים בתלת־ממד. בוחרים צבע ומזמינים בוואטסאפ, איסוף עצמי.'
        target=('../'+it['build']) if it['build'] else f"../?p={img}#{c['id']}"
        e=html.escape
        page=f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<title>{e(it['n'])} | זיצר אובג׳קטס</title>
<meta name="robots" content="noindex">
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="product"><meta property="og:site_name" content="זיצר אובג׳קטס"><meta property="og:locale" content="he_IL">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}p/{img}.html">
<meta property="og:image" content="{SITE}p/og/{img}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0;url={e(target)}">
<script>location.replace({json.dumps(target)})</script>
</head><body><a href="{e(target)}">{e(it['n'])} | זיצר אובג׳קטס</a></body></html>
'''
        open(f'p/{img}.html','w',encoding='utf-8').write(page)
for f in os.listdir('p'):
    if f.endswith('.html') and f[:-5] not in keep: os.remove('p/'+f)
for f in os.listdir('p/og'):
    if f[:-4] not in keep: os.remove('p/og/'+f)
print(len(keep),'share pages')
