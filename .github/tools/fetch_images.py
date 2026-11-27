import json, os, urllib.request, io
from PIL import Image
OUT='out'
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(r,timeout=90).read()
os.makedirs(f'{OUT}/photos',exist_ok=True); os.makedirs(f'{OUT}/accred',exist_ok=True)
tot_in=tot_out=0
for name,url in json.load(open('_build/images.json')).items():
    if name.startswith('i3d_'): continue
    b=get(url); tot_in+=len(b)
    im=Image.open(io.BytesIO(b)).convert('RGB')
    mx=900 if name.startswith('team') or name.startswith('p_') else 1800
    im.thumbnail((mx,mx),Image.LANCZOS)
    p=f'{OUT}/photos/{name}.webp'; im.save(p,'WEBP',quality=78,method=6)
    tot_out+=os.path.getsize(p); print(name,len(b)//1024,'KB ->',os.path.getsize(p)//1024,'KB')
for d,k in [('clientmoneyprotect.co.uk','cmp'),('tpos.co.uk','tpo'),('www.propertymark.co.uk','propertymark'),('ico.org.uk','ico'),('rightmove.co.uk','rightmove'),('zoopla.co.uk','zoopla'),('onthemarket.com','onthemarket')]:
    try:
        b=get(f'https://www.google.com/s2/favicons?domain={d}&sz=128')
        im=Image.open(io.BytesIO(b)).convert('RGBA'); im.save(f'{OUT}/accred/{k}.png',optimize=True)
    except Exception as e: print('fail',k,e)
print('TOTAL',tot_in//1024,'KB ->',tot_out//1024,'KB')
