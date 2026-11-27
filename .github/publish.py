"""Build the public preview.
Only PUBLISH pages are shown in full. Every other page is replaced by a
branded "under construction" page with the same file name, so all links work."""
import glob, json, os, shutil, urllib.request

OUT = '_site'
PUBLISH = ['index.html', 'about-us.html', 'contact-us.html']

UC = '''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Coming soon | Leafy Estates</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="assets/img/logo/emblem-blue.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;1,400&family=Cormorant+Garamond:wght@400;500&family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{min-height:100vh;display:grid;place-items:center;padding:32px 20px;font-family:Roboto,system-ui,sans-serif;color:#fff;text-align:center;
background:radial-gradient(90% 70% at 85% 0%,rgba(159,184,154,.28),transparent 60%),radial-gradient(80% 70% at 0% 100%,rgba(220,192,138,.16),transparent 60%),linear-gradient(150deg,#353d6b,#2d3358 55%,#1c2140)}
.box{max-width:620px}
.logo{width:190px;margin:0 auto 46px;display:block}
.eyebrow{display:inline-flex;align-items:center;gap:12px;font-size:.72rem;letter-spacing:.26em;text-transform:uppercase;color:#9fb89a;font-weight:600}
.eyebrow:before,.eyebrow:after{content:"";width:28px;height:1px;background:currentColor;opacity:.7}
h1{font-family:"Cormorant Garamond",Georgia,serif;font-weight:500;font-size:clamp(2.4rem,6vw,3.8rem);line-height:1.08;margin:22px 0 18px;letter-spacing:-.01em}
h1 em{font-family:"Playfair Display",Georgia,serif;font-style:italic;font-weight:400;color:#dcc08a}
p{color:rgba(255,255,255,.75);font-size:1.02rem;line-height:1.7;max-width:46ch;margin:0 auto}
.bar{width:220px;height:3px;border-radius:3px;background:rgba(255,255,255,.12);margin:36px auto;overflow:hidden;position:relative}
.bar:after{content:"";position:absolute;inset:0;width:40%;border-radius:3px;background:linear-gradient(90deg,#9fb89a,#dcc08a);animation:s 2.4s ease-in-out infinite}
@keyframes s{0%{transform:translateX(-100%)}100%{transform:translateX(250%)}}
.btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:10px;padding:15px 26px;border-radius:999px;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;font-weight:700;text-decoration:none;transition:transform .3s,background .3s}
.btn:hover{transform:translateY(-2px)}
.b1{background:#9fb89a;color:#1c2140}.b2{border:1px solid rgba(255,255,255,.35);color:#fff}.b2:hover{background:rgba(255,255,255,.08)}
.contact{margin-top:40px;font-size:.88rem;color:rgba(255,255,255,.6)}
.contact a{color:#fff;text-decoration:none}
</style></head>
<body><main class="box">
<a href="index.html"><img class="logo" src="assets/img/logo/primary-white.png" alt="Leafy Estates"></a>
<span class="eyebrow">Under construction</span>
<h1>This page is <em>coming soon.</em></h1>
<p>We are putting the finishing touches to this part of our new website. In the meantime, our team is happy to help.</p>
<div class="bar"></div>
<div class="btns"><a class="btn b1" href="index.html">Back to home &rarr;</a><a class="btn b2" href="contact-us.html">Contact us</a></div>
<div class="contact">Call <a href="tel:02081501988">0208 150 1988</a> &middot; <a href="mailto:enquiries@leafyestates.co.uk">enquiries@leafyestates.co.uk</a></div>
</main></body></html>
'''

shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree('assets', os.path.join(OUT, 'assets'))
pages = sorted(glob.glob('*.html'))
for p in pages:
    if p in PUBLISH:
        shutil.copy(p, os.path.join(OUT, p))
    else:
        open(os.path.join(OUT, p), 'w', encoding='utf-8').write(UC)

# Pull every generated photo / icon into the published site so nothing hotlinks.
def fetch(url, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, 'wb') as f:
            f.write(r.read())
        return True
    except Exception as e:
        print('  failed', dest, e)
        return False
img = os.path.join(OUT, 'assets', 'img')
ok = 0
for name, url in json.load(open('_build/images.json')).items():
    ext = url.rsplit('.', 1)[-1]
    dest = os.path.join(img, 'icons', name[4:] + '.png') if name.startswith('i3d_') else os.path.join(img, 'photos', f'{name}.{ext}')
    ok += fetch(url, dest)
for d, k in [('clientmoneyprotect.co.uk','cmp'),('tpos.co.uk','tpo'),('www.propertymark.co.uk','propertymark'),('ico.org.uk','ico'),('rightmove.co.uk','rightmove'),('zoopla.co.uk','zoopla'),('onthemarket.com','onthemarket')]:
    ok += fetch(f'https://www.google.com/s2/favicons?domain={d}&sz=128', os.path.join(img, 'accred', k + '.png'))
print('Images downloaded:', ok)
open(os.path.join(OUT, '.nojekyll'), 'w').close()
print('Full pages:', ', '.join(PUBLISH))
print('Under construction:', len([p for p in pages if p not in PUBLISH]))
