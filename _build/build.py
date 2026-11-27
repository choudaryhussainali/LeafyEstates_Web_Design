# Leafy Estates design prototype generator. Run: python3 build.py <outdir>
import sys, os, json, re
OUT = sys.argv[1] if len(sys.argv) > 1 else '..'
IMG = json.load(open(os.path.join(os.path.dirname(__file__), 'images.json')))

def img(name, alt='', cls='', extra=''):
    url = IMG[name]; ext = url.rsplit('.', 1)[-1]
    c = f' class="{cls}"' if cls else ''
    return f'<img src="assets/img/photos/{name}.{ext}" data-cdn="{url}" alt="{alt}"{c} loading="lazy" {extra}>'

def src(name):
    url = IMG[name]; return f'assets/img/photos/{name}.{url.rsplit(".",1)[-1]}'

# ---------- icons ----------
P = {
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>', 'arrowl':'<path d="M19 12H5M11 6l-6 6 6 6"/>',
 'chev':'<path d="m6 9 6 6 6-6"/>', 'plus':'<path d="M12 5v14M5 12h14"/>',
 'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'wa':'<path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.4L3 21z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1.2-1.3-1.8-1-1 .8a4 4 0 0 1-2.4-2.4l.8-1-1-1.8z"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 'pin':'<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'check':'<path d="m5 12 4.5 4.5L19 7"/>', 'star':'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 'heart':'<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z"/>',
 'bed':'<path d="M3 18V7M3 13h18v5M21 13a3 3 0 0 0-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.5"/>',
 'bath':'<path d="M4 12h16v3a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4v-3zM6 12V5a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/>',
 'sofa':'<path d="M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3M2 13a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2zM5 18v2M19 18v2"/>',
 'camera':'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 'shield':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'key':'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>',
 'home':'<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/>',
 'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20a6.5 6.5 0 0 0-4-6"/>',
 'bedd':'<path d="M3 20V10a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10M3 16h18M7 8V5h10v3"/>',
 'pound':'<path d="M17 20H7c2-2 2.5-4 2.5-7V8.5a3.5 3.5 0 0 1 6.5-1.8M6 13h8"/>',
 'tag':'<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 'tool':'<path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L4.4 12.4a4 4 0 0 1 5.3-5.3z"/>',
 'doc':'<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
 'chart':'<path d="M3 20h18M6 16v-4M11 16V8M16 16v-6M21 16V5"/>',
 'leaf':'<path d="M5 19c0-8 6-14 15-14 0 9-6 15-14 15"/><path d="M5 19c3-4 6-6 10-8"/>',
 'eye':'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="m21 21-5-5"/>',
 'grid':'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
 'map':'<path d="m9 4-6 2v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 'chat':'<path d="M21 12a8 8 0 0 1-11.8 7L3 21l2-6.2A8 8 0 1 1 21 12z"/>',
 'fb':'<path d="M15 3h-2a4 4 0 0 0-4 4v3H7v4h2v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/>',
 'ig':'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".5"/>',
 'li':'<path d="M4 9h4v12H4zM6 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM10 9h4v2c.6-1.2 2-2.2 4-2.2 3 0 4 2 4 5.2v7h-4v-6c0-1.5-.5-2.5-2-2.5S14 13.5 14 15v6h-4z"/>',
 'award':'<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
 'bolt':'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 'train':'<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l-2-4M15 21l2-4"/><circle cx="9" cy="14" r=".5"/><circle cx="15" cy="14" r=".5"/>',
 'school':'<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 'tree':'<path d="M12 22v-6M7 16h10l-5-13z"/>',
}
ICONS = json.load(open(os.path.join(os.path.dirname(__file__), 'icons.json')))
def ic(n, extra='', w='regular'): return f'<svg viewBox="0 0 256 256" width="20" height="20" fill="currentColor" aria-hidden="true" {extra}>{ICONS[n+"|"+w]}</svg>'
def icd(n, extra=''): return ic(n, extra, 'duotone')
A = ic('arrow')
PH = lambda t='Placeholder': f'<span class="ph-chip">{t}</span>'

PHONE='0208 150 1988'; TEL='tel:+442081501988'; WA='https://wa.me/442081501988'; EMAIL='enquiries@leafyestates.co.uk'

LANDLORD_MENU = [
 ('lettings.html','Lettings &amp; management','Tenant find to fully managed, from 10% + VAT','key'),
 ('hmo.html','HMO management','Licensing, compliance and room lets handled','users'),
 ('serviced-accommodation.html','Serviced accommodation','Short stays, hotel-standard turnovers','bedd'),
 ('guaranteed-rent.html','Guaranteed rent','Fixed monthly rent, no voids, no arrears','shield'),
 ('our-fees.html','Our fees','Clear, simple landlord fees','pound'),
 ('other-services.html','Other services','Investment, block buys and trusted partners','grid'),
]
AREA_MENU = [('harrow.html','Harrow'),('south-harrow.html','South Harrow'),('pinner.html','Pinner'),('stanmore.html','Stanmore'),('kenton.html','Kenton'),('watford.html','Watford')]

def head(title, desc):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#2d3358">
<link rel="icon" type="image/png" href="assets/img/logo/emblem-blue.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v=4.6">
<script>/* Use local photo if present, otherwise load the Higgsfield CDN copy */
document.addEventListener('error',function(e){{var t=e.target;if(t.tagName==='IMG'&&t.dataset.cdn&&!t.dataset.f){{t.dataset.f=1;t.src=t.dataset.cdn}}}},true);</script>
</head>
<body>
'''

STARS = ''.join(f'<svg viewBox="0 0 256 256" width="18" height="18" fill="currentColor" aria-hidden="true">{ICONS["star|fill"]}</svg>' for _ in range(5))
def tbi(n): return f'<span class="tbi ti-img"><img src="assets/img/topbar/{n}.svg" alt="" width="18" height="18"></span>'
WA_SVG = '<svg viewBox="0 0 448 512" width="14" height="14" fill="currentColor" aria-hidden="true">' + ICONS['wabrand'] + '</svg>'
def topbar():
    return f'''<div class="topbar"><div class="wrap">
  <div class="tb-l"><a href="{TEL}">{tbi('phone')}{PHONE}</a><a href="mailto:{EMAIL}">{tbi('mail')}{EMAIL}</a><span class="hide-m">{tbi('clock')}Mon–Fri 9–5.30 · Sat 9–12.30</span></div>
  <div class="tb-r"><a href="tenants.html#maintenance">{tbi('tool')}Report maintenance</a><a href="{WA}"><span class="tbi ti-img"><img src="assets/img/social/whatsapp.png" alt="" width="18" height="18"></span>WhatsApp us</a></div>
</div></div>
'''

def header(active='', transparent=False):
    cls = 'header transparent' if transparent else 'header solid'
    def a(href, label, key):
        return f'<a href="{href}" class="{"active" if active==key else ""}">{label}</a>'
    DTH={'lettings.html':'keys','hmo.html':'hmo','serviced-accommodation.html':'serviced','guaranteed-rent.html':'dusk','our-fees.html':'flatlay','other-services.html':'office'}
    dd = ''.join(f'<a href="{h}"><span class="di dth">{img(DTH[h],"","",'width="112" height="112"')}</span><span><strong>{t}</strong><small>{d}</small></span></a>' for h,t,d,i in LANDLORD_MENU)
    ad = ''.join(f'<a href="{h}"><span class="di dth">{img(k,"","",'width="112" height="112"')}</span><span><strong>{t}</strong><small>{pc}</small></span></a>' for h,t,pc,k in AREAS)
    ad = f'<a class="dd-all" href="areas-we-cover.html"><span class="di dth">{img("hero","","",'width="112" height="112"')}</span><span><strong>All areas we cover</strong><small>Harrow, Brent, Watford, Barnet and Hillingdon</small></span></a>' + ad
    return f'''<header class="{cls}"><div class="wrap">
  <a href="index.html" class="logo" aria-label="Leafy Estates home"><img class="l-blue" src="assets/img/logo/primary-blue.png" alt="Leafy Estates"><img class="l-white" src="assets/img/logo/primary-white.png" alt="Leafy Estates"></a>
  <nav class="nav" aria-label="Main"><ul>
    <li><a href="lettings.html" class="{"active" if active=="landlords" else ""}">Landlords {ic('chev','class="chev"')}</a><div class="dropdown">{dd}</div></li>
    <li>{a('sales.html','Sales','sales')}</li>
    <li>{a('tenants.html','Tenants','tenants')}</li>
    <li>{a('property-search.html','Properties','properties')}</li>
    <li><a href="areas-we-cover.html" class="{"active" if active=="areas" else ""}">Areas {ic('chev','class="chev"')}</a><div class="dropdown dd-areas">{ad}</div></li>
    <li>{a('about-us.html','About','about')}</li>
    <li>{a('contact-us.html','Contact','contact')}</li>
  </ul></nav>
  <div class="h-actions">
    <a class="h-phone" href="{TEL}">{ic('phone')}{PHONE}</a>
    <a class="btn btn-primary btn-sm" href="book-a-valuation.html">Book a valuation</a>
    <button class="burger" aria-label="Open menu"><span></span></button>
  </div>
</div></header>
<div class="mnav" aria-label="Mobile menu">
  <div class="mnav-top"><img src="assets/img/logo/primary-white.png" alt="Leafy Estates"><button class="mnav-close" aria-label="Close menu">&times;</button></div>
  <details><summary>Landlords</summary><div>{''.join(f'<a href="{h}">{t}</a>' for h,t,d,i in LANDLORD_MENU)}</div></details>
  <a href="sales.html">Sales</a><a href="tenants.html">Tenants</a><a href="property-search.html">Properties</a>
  <details><summary>Areas</summary><div><a href="areas-we-cover.html">All areas</a>{''.join(f'<a href="{h}">{t}</a>' for h,t in AREA_MENU)}</div></details>
  <a href="about-us.html">About</a><a href="contact-us.html">Contact</a>
  <a class="btn btn-sage" href="book-a-valuation.html">Book a free valuation {A}</a>
  <div class="mnav-contact">{PHONE}<br>{EMAIL}<br>68 South Hill Avenue, Harrow HA2 0NH</div>
</div>
'''

ACCRED=[('clientmoneyprotect.co.uk','cmp','Client Money Protect','Member'),('tpos.co.uk','tpo','The Property Ombudsman','Redress scheme'),('www.propertymark.co.uk','propertymark','Propertymark','Member'),('ico.org.uk','ico','ICO','Registered'),('rightmove.co.uk','rightmove','Rightmove','Portal'),('zoopla.co.uk','zoopla','Zoopla','Portal'),('onthemarket.com','onthemarket','OnTheMarket','Portal')]
def fav(d): return f'https://www.google.com/s2/favicons?domain={d}&sz=128'
def accred_row(light=False):
    items=''.join(f'<div class="acc acc-logo"><span class="acc-i"><img src="assets/img/accred/{k}.png" data-cdn="{fav(d)}" alt="{a} logo" width="34" height="34" loading="lazy"></span><span><strong>{a}</strong><small>{b}</small></span></div>' for d,k,a,b in ACCRED)
    return f'<div class="accred{" light" if light else ""}">{items}</div>'

def footer():
    return f'''<footer class="footer on-dark">
<div class="wrap">
  <div class="footer-cta">
    <h2 class="h2">Let&rsquo;s talk about <em class="accent">your property.</em></h2>
    <div class="btn-row"><a class="btn btn-sage" href="book-a-valuation.html">Book a free valuation {A}</a><a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a></div>
  </div>
  <div class="footer-grid">
    <div class="footer-brand">
      <img src="assets/img/logo/primary-white.png" alt="Leafy Estates">
      <div class="f-contact fc2">
        <div class="fc-row"><span class="fc-ic"><img src="assets/img/topbar/pin.svg" alt="" width="28" height="28"></span><span class="fc-tx"><small>Visit us</small>68 South Hill Avenue<br>Harrow HA2 0NH</span></div>
        <a class="fc-row" href="{TEL}"><span class="fc-ic"><img src="assets/img/topbar/phone.svg" alt="" width="28" height="28"></span><span class="fc-tx"><small>Call us</small>{PHONE}</span></a>
        <a class="fc-row" href="mailto:{EMAIL}"><span class="fc-ic"><img src="assets/img/topbar/mail.svg" alt="" width="28" height="28"></span><span class="fc-tx"><small>Email us</small>{EMAIL}</span></a>
        <div class="fc-row"><span class="fc-ic"><img src="assets/img/topbar/clock.svg" alt="" width="28" height="28"></span><span class="fc-tx"><small>Opening hours</small>Mon–Fri 9.00–5.30<br>Sat 9.00–12.30 · Sun closed</span></div>
      </div>
      <div class="socials"><a class="s-img" href="#" aria-label="Facebook"><img src="assets/img/social/facebook.png" alt="Facebook" width="40" height="40"></a><a class="s-img" href="#" aria-label="Instagram"><img src="assets/img/social/instagram.png" alt="Instagram" width="40" height="40"></a><a class="s-img" href="#" aria-label="LinkedIn"><img src="assets/img/social/linkedin.png" alt="LinkedIn" width="40" height="40"></a><a class="s-img" href="{WA}" aria-label="WhatsApp"><img src="assets/img/social/whatsapp.png" alt="WhatsApp" width="40" height="40"></a></div>
    </div>
    <div><h4>Landlords</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t,d,i in LANDLORD_MENU)}<li><a href="book-a-valuation.html">Book a valuation</a></li></ul></div>
    <div><h4>Tenants &amp; buyers</h4><ul><li><a href="property-search.html">Find a property</a></li><li><a href="tenants.html">Renting with Leafy</a></li><li><a href="tenants.html#apply">Apply for a property</a></li><li><a href="tenants.html#maintenance">Report maintenance</a></li><li><a href="sales.html">Selling your home</a></li></ul></div>
    <div><h4>Areas</h4><ul><li><a href="areas-we-cover.html">All areas</a></li>{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in AREA_MENU)}</ul></div>
    <div><h4>Company</h4><ul><li><a href="about-us.html">About us</a></li><li><a href="about-us.html#team">Meet the team</a></li><li><a href="guides.html">Guides &amp; news</a></li><li><a href="index.html#faqs">FAQs</a></li><li><a href="contact-us.html">Contact</a></li></ul></div>
  </div>
  <div class="footer-legal">
    <div>&copy; <span data-year>2026</span> Leafy Ltd t/a Leafy Estates. Company no. 10952302 · VAT no. 533183210</div>
    <nav><a href="#">Privacy policy</a><a href="#">Cookie policy</a><a href="#">Complaints procedure</a><a href="our-fees.html">Fees</a><a href="#">Terms</a></nav>
  </div>
</div></footer>
<nav class="mbar" aria-label="Quick actions"><a href="{TEL}">{ic('phone')}Call</a><a href="{WA}">{ic('wa')}WhatsApp</a><a href="property-search.html">{ic('search')}Properties</a><a class="val" href="book-a-valuation.html">{ic('home')}Valuation</a></nav>
<button class="to-top" type="button" aria-label="Back to top"><svg class="tt-ring" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" class="tt-track"/><circle cx="28" cy="28" r="26" class="tt-prog"/></svg><svg class="tt-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="M6 11l6-6 6 6"/></svg></button>
<div class="proto-flag">Design prototype · <b>v1</b></div>
<script src="assets/js/main.js?v=4.6"></script>
</body></html>'''

def page(fname, title, desc, body, active='', transparent=True):
    pal = iter(['bg-mist','bg-cream','bg-white','bg-sage','bg-sand','bg-paper','bg-stone','bg-mist','bg-cream','bg-white','bg-sage','bg-sand','bg-paper','bg-stone','bg-mist','bg-cream'])
    body = re.sub(r'class="(section(?:-sm)?) bg-(?:white|cream)"', lambda m: f'class="{m.group(1)} {next(pal)}"', body)
    html = head(title, desc) + topbar() + header(active, transparent) + '<main>' + body + '</main>' + footer()
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f: f.write(html)

def phero(title, lead, crumbs, image=None, btns=True, eyebrow='', custom=''):
    cr = '<a href="index.html">Home</a>' + ''.join(f'<span>/</span>{c}' if not c.startswith('<a') else f'<span>/</span>{c}' for c in crumbs)
    bg = img(image, '', 'bg', 'fetchpriority="high"').replace(' loading="lazy"','') if image else ''
    b = f'<div class="btn-row" style="margin-top:30px"><a class="btn btn-sage" href="book-a-valuation.html">Book a free valuation {A}</a><a class="btn btn-ghost" href="{TEL}">{ic("phone")} {PHONE}</a></div>' if btns else ''
    if custom: b = f'<div class="btn-row" style="margin-top:30px">{custom}</div>'
    ey = f'<span class="eyebrow">{eyebrow}</span>' if eyebrow else ''
    return f'''<section class="phero{'' if image else ' plain'}">{bg}<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
<div style="margin-top:26px">{ey}</div>
<h1>{title}</h1><p class="lead">{lead}</p>{b}
</div></section>'''

# ---------- components ----------
def trust():
    items=[('star',f'4.8 <span class="stars">{STARS}</span>','GetAgent rating from 115 verified reviews'),
           ('percent','10% + VAT','Fully managed. No hidden extras or set-up fees'),
           ('map','5 boroughs','Harrow, Brent, Watford, Barnet &amp; Hillingdon'),
           ('home','South Harrow','Local office at 68 South Hill Avenue, HA2')]
    cells=''.join(f'<div class="trust-item"><span class="t-badge">{icon3d(i3)}</span><div><div class="ti-n">{n}</div><small>{t}</small></div></div>' for i3,n,t in items)
    return f'<section class="trust"><div class="wrap">{cells}</div></section>'

PROPS = [
 ('p_semi','To let','let','Semi-detached · Unfurnished','£2,350','pcm','Northolt Road, South Harrow, HA2',3,2,2,'Available now'),
 ('p_flat','To let','let','Apartment · Furnished','£1,850','pcm','Station Road, Harrow, HA1',2,2,1,'Available 15 Dec'),
 ('p_terrace','To let','let','Terraced house · Part furnished','£2,100','pcm','Shaftesbury Avenue, Kenton, HA3',3,1,1,'Available now'),
 ('p_detached','Let agreed','','Detached house · Unfurnished','£4,250','pcm','Uxbridge Road, Pinner, HA5',5,3,2,'Let agreed'),
 ('p_interior','To let','let','Apartment · Furnished','£1,750','pcm','Alexandra Avenue, Rayners Lane, HA2',2,1,1,'Available Jan'),
 ('p_maisonette','To let','let','Maisonette · Unfurnished','£1,695','pcm','Hillingdon Road, Uxbridge, UB10',2,1,1,'Available now'),
]
SALE_PROPS = [
 ('sales','For sale','sale','Detached house · Freehold','£1,150,000','Guide price','Paines Lane, Pinner, HA5',5,3,3,''),
 ('p_semi','For sale','sale','Semi-detached · Freehold','£625,000','Offers over','Eastcote Lane, South Harrow, HA2',3,1,2,''),
 ('p_terrace','Under offer','','Terraced house · Freehold','£540,000','Guide price','Kenton Lane, Kenton, HA3',3,1,1,''),
]
def prop_card(p, cls=''):
    im,badge,bc,typ,price,per,addr,beds,baths,rec,avail = p
    perhtml = f' <small>{per}</small>' if per in ('pcm',) else ''
    pre = f'<small style="display:block;font-family:var(--sans);font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)">{per}</small>' if per not in ('pcm',) else ''
    return f'''<a href="property.html" class="prop {cls}">
  <div class="prop-img">{img(im, addr)}<span class="prop-badge {bc}">{badge}</span><button class="prop-fav" aria-label="Save">{ic('heart')}</button><span class="prop-count">{ic('camera')} 14</span></div>
  <div class="prop-body"><span class="prop-type">{typ}</span>{pre}<div class="prop-price">{price}{perhtml}</div><p class="prop-addr">{addr}</p>
  <div class="prop-meta"><div class="pm"><span>{ic('bed')}{beds}</span><span>{ic('bath')}{baths}</span><span>{ic('sofa')}{rec}</span></div><span class="va">View {ic('arrow','style="width:14px;height:14px"')}</span></div></div>
</a>'''

def props_section(title='Available <em class="accent">properties</em>', items=PROPS[:3], bg='bg-white', eyebrow='Latest listings', link=('property-search.html','View all properties')):
    cards = ''.join(prop_card(p, f'reveal d{i%3}') for i,p in enumerate(items))
    return f'''<section class="section {bg}"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">{eyebrow}</span><h2 class="h2">{title}</h2></div><a class="link-arrow" href="{link[0]}">{link[1]} {A}</a></div>
<div class="props">{cards}</div>
<p class="alto-note">Listings feed live from Alto. Cards shown are design mock-ups.</p>
</div></section>'''

def pack_card(tag,title,desc,price,note,items,cta,href,d=0,featured=False):
    tick='<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'
    top=f'<div class="pk-top"><span class="pk-tag">{tag}</span>' + ('<span class="ribbon">Most popular</span>' if featured else '') + '</div>'
    lis=''.join(f'<li><span class="pk-tick">{tick}</span>{x}</li>' for x in items)
    btn=f'<a class="btn {"btn-sage" if featured else "btn-line"} pk-btn" href="{href}">{cta} {A}</a>'
    return f'<div class="pack{" featured" if featured else ""} reveal d{d}">{top}<h3>{title}</h3><p class="p-desc">{desc}</p><div class="pk-price"><div class="price">{price}</div><small>{note}</small></div><ul>{lis}</ul>{btn}</div>'

def packages(bg='bg-cream', head=True):
    tick = icd('checkc')
    h = f'''<div class="sec-head"><div><span class="eyebrow">Landlord services</span><h2 class="h2">Three ways we can <em class="accent">work together</em></h2></div><a class="link-arrow" href="our-fees.html">Compare packages {A}</a></div>''' if head else ''
    return f'''<section class="section {bg}"><div class="wrap">{h}
<div class="packages pk2">
  {pack_card('Package 01','Tenant Find','We market the property, find and vet the tenant, set up the tenancy and hand it over to you.','TBC','Package details to follow',['Valuation and marketing on all major portals','Accompanied viewings','Referencing, Right to Rent and contracts','Deposit registration'],'See what&rsquo;s included','our-fees.html')}
  {pack_card('Package 02','Rent Collection','Everything in Tenant Find, plus rent collected, chased and paid to you every month.','TBC','Package details to follow',['Rent collected and paid out','Arrears chased promptly','Monthly statements','Annual rent reviews'],'See what&rsquo;s included','our-fees.html',d=1)}
  {pack_card('Package 03','Fully Managed','The complete hands-off service. We look after the property, the tenant and the paperwork.','10%','+ VAT of monthly rent',['Everything in Rent Collection','Routine inspections with photo reports','Repairs through vetted local contractors','Gas, electrical and licensing compliance','Notices, renewals and check-outs'],'Get started','book-a-valuation.html',d=2,featured=True)}
</div></div></section>'''

AREAS = [
 ('harrow.html','Harrow','HA1 · HA2 · HA3','harrow'),('south-harrow.html','South Harrow','HA2','southharrow'),('pinner.html','Pinner','HA5','pinner'),
 ('stanmore.html','Stanmore','HA7','stanmore'),('kenton.html','Kenton','HA3','kenton'),('watford.html','Watford','WD17 · WD18 · WD24','watford'),
]
def areas_section(bg='bg-cream', title='Areas we <em class="accent">cover</em>', lead='From our office on South Hill Avenue we let and manage homes across Harrow, Brent, Watford, Barnet and Hillingdon.'):
    cards = ''.join(f'<a href="{h}" class="area reveal d{i%3}">{img(im, n)}<div class="area-body"><div><h3>{n}</h3><small>{pc}</small></div><span class="area-go">{A}</span></div></a>' for i,(h,n,pc,im) in enumerate(AREAS))
    return f'''<section class="section {bg}"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Local knowledge</span><h2 class="h2">{title}</h2><p class="lead">{lead}</p></div><a class="link-arrow" href="areas-we-cover.html">All areas {A}</a></div>
<div class="areas">{cards}</div></div></section>'''

REVIEWS = [
 ('Hands-off and honest','“They found a tenant within two weeks and have handled every repair since without me having to chase. Statements arrive on time every month.”','R','Landlord, South Harrow'),
 ('Felt looked after from day one','“The team explained everything about the move, the deposit and the inventory. When the boiler failed in winter it was fixed the next morning.”','S','Tenant, Kenton'),
 ('Made HMO licensing painless','“I was worried about the new licensing rules. Leafy sorted the application, the fire safety works and the room lets. Highly recommend.”','A','HMO landlord, Harrow'),
 ('Great local knowledge','“They knew exactly what our flat would rent for in Pinner and they were right. Professional, quick to respond and easy to deal with.”','M','Landlord, Pinner'),
]
def reviews_section(bg='bg-cream'):
    cards = ''.join(f'<div class="review"><span class="stars">{STARS}</span><h4>{t}</h4><p>{q}</p><div class="review-by"><span class="avatar">{i}</span><div><strong>Reviewer name</strong><small>{w} · Google</small></div></div></div>' for t,q,i,w in REVIEWS)
    return f'''<section class="section {bg}"><div class="wrap" data-carousel>
<div class="sec-head"><div><span class="eyebrow">Reviews</span><h2 class="h2">Landlords and tenants <em class="accent">who&rsquo;ve been through it</em></h2><p class="lead">Every review shown will be a real one from Google or GetAgent. {PH('Sample wording')}</p></div>
<div class="car-btns"><button class="car-btn" data-prev aria-label="Previous">{ic('arrowl')}</button><button class="car-btn" data-next aria-label="Next">{A}</button></div></div>
<div class="reviews">{cards}</div>
<div class="review-scores"><span><strong>4.8 / 5</strong> on GetAgent · 115 reviews</span><span><strong>Google</strong> rating {PH('Add when live')}</span><a class="link-arrow" href="about-us.html#reviews">All reviews {A}</a></div>
</div></section>'''

def team_section(bg='bg-white', n=4):
    roles = ['Director','Lettings Manager','Property Manager','Lettings Negotiator','Accounts &amp; Compliance','Maintenance Coordinator','Sales Negotiator','Office Manager']
    cards = ''.join(f'<div class="member reveal d{i%4}"><div class="m-photo">{img(f"team{i+1}", "Team member")}<span class="ph-chip">AI placeholder</span></div><small>{roles[i]}</small><h3>Team member name</h3><p>Short bio to follow from Leafy. One or two lines on experience and what they look after.</p></div>' for i in range(n))
    return f'''<section class="section {bg}" id="team"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Meet the team</span><h2 class="h2">The people <em class="accent">behind the keys</em></h2><p class="lead">Your property is looked after by a small local team in South Harrow, not a call centre.</p></div><a class="link-arrow" href="about-us.html#team">About us {A}</a></div>
<div class="team">{cards}</div></div></section>'''

POSTS = [
 ('flatlay','Landlord guides','What the Renters&rsquo; Rights Act means for Harrow landlords','The end of Section 21, periodic tenancies and the new landlord database, explained in plain English.'),
 ('thermostat','Compliance','EPC rules for rentals: what&rsquo;s changing and when','Minimum energy ratings are rising. Here&rsquo;s what it means for your property and what to budget for.'),
 ('hmo','HMO','Harrow HMO licensing: a practical checklist','Mandatory, additional and selective licensing, room sizes, fire safety and how long it all takes.'),
]
def posts_section(bg='bg-white'):
    cards = ''.join(f'<a href="guides.html" class="post reveal d{i}"><div class="p-img">{img(im,t)}</div><span class="p-cat">{c}</span><h3>{t}</h3><p>{d}</p><span class="link-arrow">Read the guide {A}</span></a>' for i,(im,c,t,d) in enumerate(POSTS))
    return f'''<section class="section {bg}"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Guides &amp; news</span><h2 class="h2">Questions worth answering <em class="accent">before you let</em></h2></div><a class="link-arrow" href="guides.html">All guides {A}</a></div>
<div class="posts">{cards}</div></div></section>'''

def faq_block(items, title='Frequently asked <em class="accent">questions</em>', bg='bg-cream', lead='Can&rsquo;t see your question? Call us on ' + PHONE + ' or send us a WhatsApp.'):
    qs = ''.join(f'<details><summary>{q}<span class="qi">{ic("plus")}</span></summary><div class="qa-a">{a}</div></details>' for q,a in items)
    return f'''<section class="section {bg}" id="faqs"><div class="wrap faq-grid">
<div><span class="eyebrow">FAQs</span><h2 class="h2" style="margin:14px 0 18px">{title}</h2><p class="lead">{lead}</p><div class="btn-row" style="margin-top:26px"><a class="btn btn-primary" href="contact-us.html">Ask us a question {A}</a></div></div>
<div class="qa">{qs}</div></div></section>'''

HOME_FAQ = [
 ('How much does a letting agent cost in Harrow?','Our fully managed service is 10% + VAT of the monthly rent. Details of our other packages are on the <a href="our-fees.html" style="text-decoration:underline">fees page</a>. There are no hidden set-up charges.'),
 ('What does the Renters&rsquo; Rights Act mean for me?','It ends Section 21 &ldquo;no-fault&rdquo; evictions and moves tenancies onto rolling periodic terms. We keep your paperwork, notices and compliance in line with the new rules so you don&rsquo;t have to.'),
 ('Which areas do you cover?','Harrow, Brent, Watford, Barnet and Hillingdon, including South Harrow, Pinner, Stanmore, Kenton, Wembley and Uxbridge.'),
 ('Do you manage HMOs?','Yes. HMO management is one of our specialisms, from licensing applications and fire safety to letting individual rooms and managing shared houses.'),
 ('How quickly can you find a tenant?','Most well-priced homes in our area are let within two to three weeks. We&rsquo;ll give you an honest rental valuation so the property doesn&rsquo;t sit empty.'),
 ('Can I switch to Leafy from another agent?','Yes, and it&rsquo;s simpler than most landlords expect. We handle the handover, the deposit transfer and introductions to your tenant.'),
]

def contact_block(bg='bg-cream', id_=''):
    return f'''<section class="section {bg}" {f'id="{id_}"' if id_ else ''}><div class="wrap">
<div class="contact-grid">
  <div class="contact-info on-dark"><span class="eyebrow">Visit or call</span><h2 class="h2">Come and see us in <em class="accent">South Harrow</em></h2>
    <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/pin.svg" alt="" width="24" height="24"></span><div><small>Office</small>68 South Hill Avenue<br>Harrow HA2 0NH</div></div>
    <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/phone.svg" alt="" width="24" height="24"></span><div><small>Phone &amp; WhatsApp</small><a href="{TEL}">{PHONE}</a></div></div>
    <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/mail.svg" alt="" width="24" height="24"></span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
    <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/clock.svg" alt="" width="24" height="24"></span><div><small>Opening hours</small><div class="hours"><span>Mon – Fri</span><span>9.00am – 5.30pm</span><span>Saturday</span><span>9.00am – 12.30pm</span><span>Sunday</span><span>Closed</span></div></div></div>
  </div>
  <form class="contact-form" data-demo><h3>Send us a message</h3><p class="muted" style="font-size:.92rem">We reply within one working day.</p>
    <div class="grid-2f"><div class="field"><label>Name</label><input required placeholder="Your name"></div><div class="field"><label>Phone</label><input placeholder="07..."></div></div>
    <div class="field"><label>Email</label><input type="email" required placeholder="you@email.com"></div>
    <div class="field"><label>I am a</label><select><option>Landlord</option><option>Tenant</option><option>Seller</option><option>Buyer</option><option>Other</option></select></div>
    <div class="field"><label>Message</label><textarea placeholder="How can we help?"></textarea></div>
    <label class="check"><input type="checkbox" required> I agree to Leafy Estates contacting me about my enquiry, in line with the privacy policy.</label>
    <button class="btn btn-primary" type="submit">Send message {A}</button>
  </form>
</div></div></section>'''

def map_block():
    return '<div class="map"><iframe title="Leafy Estates office map" loading="lazy" src="https://www.google.com/maps?q=68+South+Hill+Avenue,+Harrow+HA2+0NH&output=embed"></iframe></div>'

def banner(image, title, text, btn=('book-a-valuation.html','Book a free valuation'), bg='bg-white'):
    return f'''<section class="section-sm {bg}"><div class="wrap"><div class="banner on-dark reveal">{img(image,'')}
<span class="eyebrow">Leafy Estates</span><h2 class="h2">{title}</h2><p>{text}</p><a class="btn btn-sage" href="{btn[0]}">{btn[1]} {A}</a></div></div></section>'''

def cta_band(bg='bg-cream'):
    return f'''<section class="section-sm {bg}"><div class="wrap cta-band">
<div class="cta-box light reveal"><span class="eyebrow">Landlords</span><h3>What could your property rent for?</h3><p>Book a free, no-obligation rental valuation with a local expert.</p><div class="btn-row"><a class="btn btn-primary" href="book-a-valuation.html">Book a valuation {A}</a><a class="btn btn-ghost" href="{WA}">WhatsApp us</a></div></div>
<div class="cta-box dark on-dark reveal d1"><span class="eyebrow">Tenants</span><h3>Be first to hear about new homes.</h3><p>Register for property alerts across Harrow and the surrounding areas.</p><form class="inline-form" data-demo><input type="email" placeholder="Your email address" required><button class="btn btn-sage btn-sm" type="submit">Notify me</button></form></div>
</div></section>'''

def icon3d(name, alt=''):
    return ic(name)
def features(items, cls=''):
    return '<div class="features fx">' + ''.join(f'<div class="feature reveal d{i%3}"><div class="fi">{icon3d(i_)}</div><span class="f-no">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i,(i_,t,d) in enumerate(items)) + '</div>'

def steps(items):
    return '<div class="steps">' + ''.join(f'<div class="step reveal d{i%4}"><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(items)) + '</div>'

def ticks(items): return '<ul class="ticks">' + ''.join(f'<li>{icd("checkc")}<span>{t}</span></li>' for t in items) + '</ul>'

# ====================== PAGES ======================
# ---- Home ----
home = f'''
<section class="hero">
  <div class="hero-media">{img('hero','Tree-lined street of family homes in Harrow').replace(' loading="lazy"',' fetchpriority="high"')}</div>
  <div class="wrap"><div class="hero-grid">
    <div class="reveal in">
      <span class="eyebrow" style="color:var(--sage)">Lettings &amp; property management · Harrow</span>
      <h1 class="display">Your property, <em class="accent" style="color:var(--sage)">in safe hands.</em></h1>
      <p class="lead">Local lettings, HMO and property management specialists in South Harrow, looking after landlords and tenants across North West London and Hertfordshire.</p>
      <div class="btn-row"><a class="btn btn-sage" href="book-a-valuation.html">Book a free valuation {A}</a><a class="btn btn-ghost" href="{TEL}">{ic('phone')} {PHONE}</a></div>
    </div>
    <div class="search-card reveal in d2">
      <div class="tabs" data-tabs><button class="tab active" data-mode="rent">To rent</button><button class="tab" data-mode="buy">To buy</button><button class="tab" data-mode="val">Valuation</button></div>
      <form class="search-body" action="property-search.html">
        <div class="field"><label>Location</label><input placeholder="Town, street or postcode, e.g. HA2"></div>
        <div class="grid-2f"><div class="field"><label>Bedrooms</label><select><option>Any</option><option>1+</option><option>2+</option><option>3+</option><option>4+</option></select></div>
        <div class="field"><label data-price-label>Max rent (pcm)</label><select><option>No max</option><option>£1,500</option><option>£2,000</option><option>£2,500</option><option>£3,500</option></select></div></div>
        <button class="btn btn-primary" type="submit">{ic('search')} Search properties</button>
        <p class="search-note">Or <a href="property-search.html" style="text-decoration:underline">browse all homes</a> available now</p>
      </form>
    </div>
  </div>
  </div>
</section>
{trust()}
<section class="section bg-white"><div class="wrap intro reveal">
  <span class="eyebrow">Welcome to Leafy Estates</span>
  <h2 class="h2">Independent letting agents serving <em class="accent">Harrow &amp; beyond</em></h2>
  <p class="lead">We find great tenants, keep properties compliant and handle the day-to-day, so landlords can enjoy the returns without the stress. From single lets to HMOs and serviced accommodation, every property gets the same personal care.</p>
  <div class="divider"></div>
</div></section>
<section class="section bg-cream"><div class="wrap">
  <div class="tiles">
    <a href="lettings.html" class="tile t-7 tall reveal">{img('living','')}<span class="tag">Landlords</span><div class="tile-body"><h3 class="h3">Lettings &amp; management</h3><p>Tenant find, rent collection or fully managed from 10% + VAT.</p><span class="link-arrow">Discover {A}</span></div></a>
    <a href="hmo.html" class="tile t-5 tall reveal d1">{img('hmo','')}<span class="tag">Specialist</span><div class="tile-body"><h3 class="h3">HMO management</h3><p>Licensing, compliance and room lets handled end to end.</p><span class="link-arrow">Discover {A}</span></div></a>
    <a href="serviced-accommodation.html" class="tile t-4 reveal">{img('serviced','')}<div class="tile-body"><h3 class="h3">Serviced accommodation</h3><p>Short stays with hotel-standard turnovers.</p><span class="link-arrow">Discover {A}</span></div></a>
    <a href="guaranteed-rent.html" class="tile t-4 reveal d1">{img('keys','')}<div class="tile-body"><h3 class="h3">Guaranteed rent</h3><p>A fixed monthly income with no voids.</p><span class="link-arrow">Discover {A}</span></div></a>
    <a href="sales.html" class="tile t-4 reveal d2">{img('sales','')}<div class="tile-body"><h3 class="h3">Sales</h3><p>Selling your home with local expertise.</p><span class="link-arrow">Discover {A}</span></div></a>
  </div>
</div></section>
{packages('bg-white')}
<section class="section bg-cream"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Why Leafy</span><h2 class="h2">A specialist, <em class="accent">not a department</em></h2><p class="lead">Lettings and property management is what we do every day. That focus is the reason landlords move their portfolios to us.</p></div></div>
  {features([('pin','Local office, local people','Based on South Hill Avenue since day one. We know the streets, the schools and what each postcode rents for.'),('shield','Compliance handled','Gas, electrical, EPC, deposits, Right to Rent and licensing. We track every certificate and deadline.'),('pound','Rent paid on time','Rent collected, chased and paid out promptly, with clear monthly statements.'),('tool','Maintenance sorted','A trusted network of vetted local contractors, with repairs reported, tracked and signed off.'),('eye','Regular inspections','Routine visits with photo reports, so you always know how your property is being looked after.'),('chat','One point of contact','A named property manager who answers the phone, replies on WhatsApp and knows your property.')])}
</div></section>
{banner('dusk','Your property in <em class="accent">safe hands</em>','From finding the right tenant to managing your property day to day, we take care of the details that matter, with a genuinely personal approach.')}
{props_section()}
<section class="split">
  <div class="split-text"><span class="eyebrow">Our services</span>
    <ul class="svc-list" data-swap="#svcimg">
      <li><a href="lettings.html" data-img="{src('living')}" data-cdn="{IMG['living']}">Lettings &amp; management {A}</a></li>
      <li><a href="hmo.html" data-img="{src('hmo')}" data-cdn="{IMG['hmo']}">HMO management {A}</a></li>
      <li><a href="serviced-accommodation.html" data-img="{src('serviced')}" data-cdn="{IMG['serviced']}">Serviced accommodation {A}</a></li>
      <li><a href="guaranteed-rent.html" data-img="{src('keys')}" data-cdn="{IMG['keys']}">Guaranteed rent {A}</a></li>
      <li><a href="sales.html" data-img="{src('sales')}" data-cdn="{IMG['sales']}">Residential sales {A}</a></li>
      <li><a href="book-a-valuation.html" data-img="{src('manager')}" data-cdn="{IMG['manager']}">Free valuations {A}</a></li>
      <li><a href="other-services.html" data-img="{src('office')}" data-cdn="{IMG['office']}">Investment &amp; other services {A}</a></li>
    </ul></div>
  <div class="split-media">{img('living','Leafy Estates services','','id="svcimg"')}</div>
</section>
{areas_section('bg-white')}
<section class="section bg-navy on-dark"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Real results</span><h2 class="h2">Numbers that <em class="accent">matter to landlords</em></h2></div><span style="color:rgba(255,255,255,.5);font-size:.85rem">{PH('Figures to confirm with Leafy')}</span></div>
  <div class="stats"><div class="stat reveal"><div class="n">14 days</div><p>Average time to let a well-priced home</p></div><div class="stat reveal d1"><div class="n">98%</div><p>Rent collected on time across our managed portfolio</p></div><div class="stat reveal d2"><div class="n">300+</div><p>Homes and rooms let and managed</p></div><div class="stat reveal d3"><div class="n">4.8★</div><p>Average rating from 115 GetAgent reviews</p></div></div>
</div></section>
{reviews_section('bg-cream')}
{team_section('bg-white')}
{posts_section('bg-cream')}
{faq_block(HOME_FAQ, bg='bg-white')}
{contact_block('bg-cream')}
'''
page('index.html','Property Management &amp; Letting Agents in Harrow | Leafy Estates','Local lettings, HMO and property management specialists in South Harrow. Fully managed from 10% + VAT. Book a free valuation.', home, '', True)

# ---- Service page template ----
def service_page(fname, title, h1, lead, image, eyebrow, intro_title, intro, tick_items, side_img, feats, step_items, faqs, extra='', show_pack=False, stamp=None):
    st = f'<div class="stamp"><div class="n">{stamp[0]}</div><small>{stamp[1]}</small></div>' if stamp else ''
    body = f'''{phero(h1, lead, ['<a href="lettings.html">Landlords</a>', eyebrow], image, True, eyebrow)}
{trust()}
<section class="section bg-white"><div class="wrap two-col">
  <div class="reveal"><span class="eyebrow">{eyebrow} {PH('Draft copy')}</span><h2 class="h2" style="margin:16px 0 20px">{intro_title}</h2><p class="lead">{intro}</p>{ticks(tick_items)}<div class="btn-row"><a class="btn btn-primary" href="book-a-valuation.html">Book a free valuation {A}</a><a class="btn btn-ghost" href="contact-us.html">Ask a question</a></div></div>
  <div class="media-frame reveal d1">{img(side_img,'')}{st}</div>
</div></section>
<section class="section bg-cream"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">What&rsquo;s included</span><h2 class="h2">Everything handled, <em class="accent">properly</em></h2></div></div>{features(feats)}</div></section>
{extra}
{packages('bg-white') if show_pack else ''}
<section class="section bg-navy on-dark"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">How it works</span><h2 class="h2">Simple from <em class="accent">the first call</em></h2></div><a class="btn btn-sage" href="book-a-valuation.html">Start today {A}</a></div>{steps(step_items)}</div></section>
{reviews_section('bg-cream')}
{faq_block(faqs, bg='bg-white')}
{cta_band('bg-cream')}
'''
    page(fname, title, lead, body, 'landlords', True)

STEPS_LET = [('Free valuation','We visit, advise on rent and what the property needs to be compliant and let-ready.'),('Marketing','Professional photos and listings on Rightmove, Zoopla and OnTheMarket, plus our tenant database.'),('Tenant &amp; move-in','Viewings, referencing, Right to Rent, contracts, inventory and deposit registration.'),('Ongoing management','Rent, repairs, inspections, renewals and compliance, all handled for you.')]

service_page('lettings.html','Lettings &amp; Property Management Harrow | Leafy Estates',
 'Lettings &amp; property <em class="accent">management</em>',
 'From finding the right tenant to looking after the property day to day. Fully managed from 10% + VAT.',
 'living','Lettings &amp; management','Letting made simple, <em class="accent">management made personal</em>',
 'Whether you have one flat or a growing portfolio, we tailor the service to how involved you want to be. Every landlord gets a named property manager and every property gets the same care.',
 ['Accurate rental valuations based on live local evidence','Thorough tenant referencing and Right to Rent checks','Rent collection with clear monthly statements','Repairs and maintenance through vetted local trades','Full compliance with the Renters&rsquo; Rights Act'],
 'manager',
 [('tag','Marketing that lets','Professional photography, floorplans and portal listings that put your home in front of the right tenants fast.'),('users','Tenant referencing','Credit, employment, landlord references and Right to Rent checks before anyone moves in.'),('doc','Contracts &amp; deposits','Tenancy agreements, inventories and deposit protection handled correctly.'),('pound','Rent collection','Rent collected and paid to you promptly, with arrears chased from day one.'),('eye','Inspections','Regular visits with photo reports so you always know the condition of your property.'),('shield','Compliance','Gas, EICR, EPC, smoke and CO alarms and licensing tracked and renewed on time.')],
 STEPS_LET,
 [('What is included in fully managed?','Everything from marketing and referencing to rent collection, maintenance, inspections, renewals and compliance. See the <a href="our-fees.html" style="text-decoration:underline">fees page</a> for a full list.'),('How much does it cost?','Fully managed is 10% + VAT of the monthly rent. Our other packages will be published shortly.'),('Can I choose my own contractors?','Yes. We can use your preferred trades or our vetted local network, whichever you prefer.'),('How often do you inspect?','Typically every three to six months, with a photo report sent to you after each visit.')],
 show_pack=True, stamp=('10%','+ VAT fully managed'))

service_page('hmo.html','HMO Management Harrow | Licensing &amp; Compliance | Leafy Estates',
 'HMO management <em class="accent">done properly</em>',
 'Specialist management for houses in multiple occupation, from licensing applications to letting and looking after every room.',
 'hmo','HMO management','The HMO specialists <em class="accent">in Harrow</em>',
 'HMOs carry more rules, more tenants and more risk. We manage them every day, so you get the higher yield without the extra workload. We know Harrow&rsquo;s licensing schemes inside out.',
 ['Mandatory, additional and selective licence applications','Fire safety, room sizes and amenity standards checked','Room-by-room marketing and tenant matching','Bills, cleaning and communal area management','Regular compliance audits and inspections'],
 'hmo',
 [('doc','Licensing','We prepare and submit licence applications and liaise with the council on conditions.'),('shield','Fire &amp; safety','Fire doors, alarms, emergency lighting and risk assessments kept up to date.'),('users','Room lets','Individual rooms marketed and let to well-referenced professionals.'),('tool','Communal upkeep','Cleaning, gardens and repairs to shared spaces arranged and checked.'),('pound','Bills &amp; utilities','Utility accounts, council tax and broadband managed for all-inclusive lets.'),('chart','Yield reporting','Clear reporting on occupancy, income and costs for each property.')],
 [('HMO review','We assess the property, licensing requirements and room-by-room rental potential.'),('Compliance','We plan any works needed and submit the licence application.'),('Letting rooms','Rooms are marketed, viewed and let to vetted tenants.'),('Full management','Bills, cleaning, repairs, inspections and renewals handled.')],
 [('Does my property need an HMO licence?','A large HMO (five or more people forming two or more households) always needs a mandatory licence. Harrow also runs additional and selective schemes in some wards. We&rsquo;ll check your address for you.'),('Can you convert my house into an HMO?','We can advise on layout, room sizes, planning and Article 4 restrictions, and introduce trusted builders.'),('Do you manage bills-inclusive HMOs?','Yes. We set up and manage utilities, broadband and council tax for all-inclusive room lets.')],
 stamp=('HMO','licensing specialists'))

service_page('serviced-accommodation.html','Serviced Accommodation Management London | Leafy Estates',
 'Serviced <em class="accent">accommodation</em>',
 'Short and mid-stay lets managed to hotel standard, for landlords who want stronger returns without the hands-on work.',
 'serviced','Serviced accommodation','Hotel-standard stays, <em class="accent">fully managed</em>',
 'We set up, list and run your property as serviced accommodation for contractors, relocating families and business travellers, with professional cleaning and linen between every stay.',
 ['Property set-up, furnishing advice and styling','Listings on Airbnb, Booking.com and corporate channels','Dynamic pricing to maximise occupancy','Professional cleaning and linen after every stay','Guest communication and check-in, seven days a week'],
 'serviced',
 [('home','Set-up &amp; styling','Furnishing packs, photography and listings that convert.'),('chart','Revenue management','Pricing adjusted to demand, seasons and local events.'),('chat','Guest care','Enquiries, check-ins and guest messages handled for you.'),('sun','Housekeeping','Hotel-standard cleans, fresh linen and restocks between guests.'),('shield','Compliance','Safety certificates, insurance guidance and local rules covered.'),('doc','Monthly reporting','Bookings, income and costs reported clearly every month.')],
 [('Assessment','We review the location, layout and projected income.'),('Set-up','Furnishing, photography and listings prepared.'),('Go live','Bookings open across all channels.'),('Ongoing','Guests, cleaning, maintenance and reporting managed.')],
 [('Is serviced accommodation allowed in London?','Short lets of under 90 nights a year are allowed without planning permission in Greater London. Beyond that, or for mid-stay corporate lets, we&rsquo;ll advise on the rules for your property.'),('What returns can I expect?','It depends on location and season. We&rsquo;ll give you a projection before you commit. ' + PH('Client to confirm')),('Who pays for cleaning?','Cleaning is usually charged to guests per stay. We&rsquo;ll explain the full cost structure at valuation.')],
 stamp=('7 days','guest support'))

service_page('guaranteed-rent.html','Guaranteed Rent Harrow | Fixed Monthly Income | Leafy Estates',
 'Guaranteed rent, <em class="accent">every month</em>',
 'A fixed rent paid on the same day every month for the length of the agreement, with no voids, no arrears and no management fees.',
 'keys','Guaranteed rent','Peace of mind, <em class="accent">paid monthly</em>',
 'We lease your property on a fixed term and pay you an agreed rent every month, whether it&rsquo;s occupied or not. We take care of tenants, day-to-day maintenance and the property while it&rsquo;s with us.',
 ['Fixed rent paid on the same date every month','No void periods and no tenant arrears','No management or letting fees','Day-to-day maintenance handled','Property returned in good condition at the end of the term'],
 'keys',
 [('pound','Fixed income','A guaranteed amount every month for the full term, typically three to five years.'),('shield','No voids','You&rsquo;re paid whether the property is occupied or not.'),('tool','Maintenance','Minor repairs and upkeep covered during the agreement.'),('eye','Inspections','Regular visits with reports so you can see how the property is kept.'),('doc','Clear contract','A straightforward company let agreement reviewed with you.'),('home','Hand-back','The property is returned in the condition it was let, fair wear and tear excepted.')],
 [('Property review','We view the property and agree a guaranteed rent figure.'),('Agreement','A fixed-term company let is signed with clear terms.'),('Rent starts','Your first payment is made on the agreed date.'),('Hands off','We manage the property for the full term.')],
 [('How is the guaranteed rent calculated?','We look at local market rents, the property&rsquo;s condition and the length of the term. ' + PH('Client to confirm')),('Who is responsible for major repairs?','Structural and major repairs usually remain with the owner. Day-to-day maintenance is handled by us. The agreement sets this out clearly.'),('Can I end the agreement early?','Break clauses can be agreed at the start. We&rsquo;ll talk you through the options.')],
 stamp=('0','void months'))

# ---- Fees ----
tick = icd('checkc')
fees = f'''{phero('Clear, simple <em class="accent">landlord fees</em>','No hidden extras and no surprises. Our fully managed service is 10% + VAT of the monthly rent.',['<a href="lettings.html">Landlords</a>','Our fees'],'manager',True,'Our fees')}
{packages('bg-cream', head=False)}
<section class="section bg-white"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Fee schedule</span><h2 class="h2">What you <em class="accent">pay</em></h2><p class="lead">All fees shown include VAT where stated. Full terms are provided before you instruct us.</p></div></div>
  <div class="table-scroll"><table class="fee-table">
    <thead><tr><th>Service</th><th>Tenant Find</th><th>Rent Collection</th><th>Fully Managed</th></tr></thead>
    <tbody>
      <tr><td>Monthly fee</td><td>{PH('TBC')}</td><td>{PH('TBC')}</td><td>10% + VAT (12% inc. VAT)</td></tr>
      <tr><td>Marketing, photography &amp; portal listings</td><td>{tick}</td><td>{tick}</td><td>{tick}</td></tr>
      <tr><td>Referencing &amp; Right to Rent checks</td><td>{tick}</td><td>{tick}</td><td>{tick}</td></tr>
      <tr><td>Tenancy agreement &amp; deposit registration</td><td>{tick}</td><td>{tick}</td><td>{tick}</td></tr>
      <tr><td>Rent collection &amp; monthly statements</td><td>–</td><td>{tick}</td><td>{tick}</td></tr>
      <tr><td>Arrears management</td><td>–</td><td>{tick}</td><td>{tick}</td></tr>
      <tr><td>Maintenance &amp; contractor management</td><td>–</td><td>–</td><td>{tick}</td></tr>
      <tr><td>Routine inspections with photo reports</td><td>–</td><td>–</td><td>{tick}</td></tr>
      <tr><td>Compliance tracking (gas, EICR, EPC, licensing)</td><td>–</td><td>–</td><td>{tick}</td></tr>
      <tr><td>Renewals, notices &amp; check-out</td><td>–</td><td>–</td><td>{tick}</td></tr>
    </tbody></table></div>
  <p class="ph-note" style="margin-top:24px"><strong>Placeholder:</strong> package names, inclusions and the Tenant Find and Rent Collection prices will be updated when Leafy sends the final package details. Additional one-off fees (inventories, EPCs, gas certificates) to be listed here if applicable.</p>
  <p class="muted" style="font-size:.86rem;margin-top:22px">Leafy Estates is a member of the [redress scheme] and [client money protection scheme]. {PH('Scheme names &amp; certificates to confirm')}</p>
</div></section>
{faq_block([('Is VAT included?','The fully managed fee is 10% + VAT, which is 12% including VAT, calculated on the monthly rent.'),('Are there any set-up fees?','Any one-off charges will be listed clearly in the table above before you instruct us. ' + PH('Client to confirm')),('Can I change package later?','Yes. You can move between packages at any time with notice.'),('Where are the tenant fees?','Fees for tenants are set by the Tenant Fees Act and are listed on our <a href="tenants.html" style="text-decoration:underline">tenants page</a>.')], bg='bg-cream')}
{cta_band('bg-white')}
'''
page('our-fees.html','Letting Agent Fees Harrow | Landlord Fees | Leafy Estates','Clear landlord fees. Fully managed from 10% + VAT of the monthly rent.', fees, 'landlords', True)

# ---- Other services ----
os_items = [('chart','Property investment','Sourcing buy-to-let and HMO opportunities that suit your goals and budget.'),('grid','Block acquisitions','Buying and managing blocks and portfolios, with yield analysis and due diligence.'),('tag','Auction support','Guidance on buying and selling at auction, including legal pack reviews.'),('users','Assisted &amp; supported living','Partnering with care providers and housing associations on long-term leases.'),('pound','Mortgages &amp; finance','Introductions to independent mortgage brokers for buy-to-let and remortgages.'),('doc','Conveyancing &amp; surveys','Trusted local solicitors and RICS surveyors for purchases and sales.')]
other = f'''{phero('Investment &amp; <em class="accent">other services</em>','Beyond lettings: help with sourcing, buying and financing property, through our team and a network of trusted partners.',['<a href="lettings.html">Landlords</a>','Other services'],'office',True,'Other services')}
<section class="section bg-white"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">How we can help {PH('Services to confirm')}</span><h2 class="h2">Support for <em class="accent">every stage</em></h2><p class="lead">Leafy will confirm which of these services remain on offer. Any that are dropped will be removed before launch.</p></div></div>
  {features(os_items)}
</div></section>
<section class="section bg-cream"><div class="wrap two-col">
  <div class="media-frame reveal">{img('harrow','')}</div>
  <div class="reveal d1"><span class="eyebrow">Investors</span><h2 class="h2" style="margin:16px 0 18px">Growing a portfolio <em class="accent">in North West London?</em></h2><p class="lead">We help investors find, finance and manage the right properties, with honest numbers on yields, licensing and costs before you buy.</p>{ticks(['Deal sourcing across Harrow, Brent and Hillingdon','HMO and conversion potential assessed','Full management once you complete'])}<a class="btn btn-primary" href="contact-us.html">Talk to our team {A}</a></div>
</div></section>
<section class="section-sm bg-white"><div class="wrap"><div class="sec-head stack"><span class="eyebrow">Trusted partners</span></div>
<div style="display:flex;gap:14px;flex-wrap:wrap">{''.join(f'<span class="badge-ph" style="height:70px;min-width:160px">Partner logo</span>' for _ in range(6))}</div></div></section>
{cta_band('bg-cream')}
'''
page('other-services.html','Property Investment &amp; Other Services Harrow | Leafy Estates','Property investment, block acquisitions, mortgages, conveyancing and other services from Leafy Estates.', other, 'landlords', True)

# ---- Sales ----
sales = f'''{phero('Selling your home <em class="accent">in Harrow</em>','Accurate pricing, premium presentation and honest advice from a local agent who knows the market street by street.',['Sales'],'sales',False,'Residential sales', custom=f'''<a class="btn btn-sage" href="book-a-valuation.html">Book a free sales valuation {A}</a><a class="btn btn-ghost" href="{TEL}">{ic('phone')} {PHONE}</a>''')}
<section class="section bg-cream"><div class="wrap why">
  <div class="why-media reveal">{img('sales','')}<div class="float-card"><img src="assets/img/logo/emblem-blue.png" alt=""><div><strong>Free market appraisal</strong><small>Local valuer, no obligation</small></div></div></div>
  <div><span class="eyebrow">Why sell with Leafy</span><h2 class="h2" style="margin-top:14px">A considered, <em class="accent">personal sale</em></h2>
  <ol class="num-list">
    <li><div><h3>Priced on local evidence</h3><p>Valuations backed by recent sales on your street and in your postcode, not guesswork to win the instruction.</p></div></li>
    <li><div><h3>Presentation that sells</h3><p>Professional photography, floorplans and listings on the major portals that show your home at its best.</p></div></li>
    <li><div><h3>Buyers who can proceed</h3><p>Every buyer is qualified for finance and chain position before an offer goes to you.</p></div></li>
    <li><div><h3>Progressed to completion</h3><p>We chase solicitors, surveyors and the chain, and keep you updated every step of the way.</p></div></li>
  </ol></div>
</div></section>
{props_section('From our <em class="accent">portfolio</em>', SALE_PROPS, 'bg-white', 'Homes for sale')}
<section class="section bg-navy on-dark"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">The process</span><h2 class="h2">From valuation <em class="accent">to keys</em></h2></div></div>{steps([('Valuation','A local valuer visits and gives you an honest market appraisal.'),('Launch','Photography, floorplans and a portal-ready listing.'),('Viewings &amp; offers','Accompanied viewings and qualified offers negotiated for you.'),('Completion','Sales progression right through to exchange and completion.')])}</div></section>
{reviews_section('bg-cream')}
{faq_block([('How much is my home worth?','Book a free valuation and a local expert will visit and give you an accurate figure based on recent local sales.'),('How long does it take to sell?','It depends on price and demand. Most well-priced homes in our area agree a sale within a few weeks.'),('Do you sell and let?','Yes. If you&rsquo;re undecided, we can value your home for both sale and rent so you can compare.')], bg='bg-white')}
'''
page('sales.html','Estate Agents Harrow | Sell Your Home | Leafy Estates','Selling your home in Harrow and North West London. Book a free sales valuation with Leafy Estates.', sales, 'sales', True)

# ---- Book a valuation ----
val = f'''{phero('Book a free <em class="accent">valuation</em>','Find out what your property could rent or sell for. A local expert will be in touch within one working day.',['Book a valuation'],None,False,'Free &amp; no obligation')}
<section class="section bg-cream" style="padding-top:20px"><div class="wrap two-col top">
  <form class="contact-form" data-demo style="background:#fff;border-radius:28px;box-shadow:var(--shadow)">
    <h3>Your property</h3><p class="muted" style="font-size:.92rem;margin-bottom:22px">Takes about a minute.</p>
    <div class="field"><label>Valuation type</label><div class="seg" data-tabs><button class="active">Lettings</button><button>Sales</button><button>Both</button></div></div>
    <div class="grid-2f"><div class="field"><label>Postcode</label><input placeholder="e.g. HA2 0NH" required></div><div class="field"><label>Property type</label><select><option>House</option><option>Flat / apartment</option><option>Maisonette</option><option>HMO</option><option>Other</option></select></div></div>
    <div class="field"><label>Address</label><input placeholder="House number and street"></div>
    <div class="grid-2f"><div class="field"><label>Bedrooms</label><select><option>Studio</option><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5+</option></select></div><div class="field"><label>Currently</label><select><option>Vacant</option><option>Tenanted</option><option>Owner occupied</option><option>With another agent</option></select></div></div>
    <h3 style="margin-top:20px;font-size:1.4rem">Your details</h3>
    <div class="grid-2f"><div class="field"><label>Full name</label><input required placeholder="Your name"></div><div class="field"><label>Phone</label><input required placeholder="07..."></div></div>
    <div class="field"><label>Email</label><input type="email" required placeholder="you@email.com"></div>
    <div class="field"><label>Preferred day / time</label><input type="text" placeholder="e.g. Weekday mornings"></div>
    <label class="check"><input type="checkbox" required> I agree to Leafy Estates contacting me about this valuation.</label>
    <button class="btn btn-primary" type="submit" style="width:100%">Request my valuation {A}</button>
  </form>
  <div>
    <div class="media-frame" style="aspect-ratio:4/3">{img('manager','')}</div>
    <h3 class="h3" style="margin:30px 0 8px;color:var(--navy)">What happens next?</h3>
    <ol class="num-list" style="margin-top:10px">
      <li><div><h3>We call you</h3><p>Within one working day to arrange a time that suits you.</p></div></li>
      <li><div><h3>We visit</h3><p>A local expert views the property, usually in under 30 minutes.</p></div></li>
      <li><div><h3>You get a clear figure</h3><p>A written valuation with local evidence and honest advice.</p></div></li>
    </ol>
    <p class="muted">Prefer to talk? Call <a href="{TEL}" style="color:var(--navy);font-weight:600">{PHONE}</a> or <a href="{WA}" style="color:var(--navy);font-weight:600">WhatsApp us</a>.</p>
  </div>
</div></section>
{trust()}
'''
page('book-a-valuation.html','Free Property Valuation Harrow | Leafy Estates','Book a free lettings or sales valuation in Harrow and North West London.', val, '', False)

# ---- Tenants ----
ten = f'''{phero('Renting <em class="accent">with Leafy</em>','Good homes, fair processes and a team that answers the phone. Everything you need to know about renting with us.',['Tenants'],'tenants',False,'Tenants', custom=f'''<a class="btn btn-sage" href="property-search.html">Find a property {A}</a><a class="btn btn-ghost" href="#apply">Apply for a property</a><a class="btn btn-ghost" href="#maintenance">{ic('tool')} Report maintenance</a>''')}
<section class="section bg-cream"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Your journey</span><h2 class="h2">From viewing <em class="accent">to moving in</em></h2></div></div>
{steps([('Find a home','Browse our latest listings or register for alerts and be first to hear.'),('View &amp; apply','Book a viewing, then apply online with a holding deposit.'),('Referencing','We check references, affordability and Right to Rent.'),('Move in','Sign your agreement, pay the first month and deposit, and collect your keys.')])}</div></section>
<section class="section bg-white" id="apply"><div class="wrap two-col">
  <div class="media-frame reveal">{img('tenants','')}</div>
  <div class="reveal d1"><span class="eyebrow">Apply</span><h2 class="h2" style="margin:16px 0 18px">Applying for <em class="accent">a property</em></h2><p class="lead">Once your offer is accepted we&rsquo;ll send a secure online application. You&rsquo;ll need:</p>
  {ticks(['Photo ID and proof of Right to Rent','Proof of income or employment','Previous landlord reference','A UK-based guarantor if required'])}
  <div class="btn-row"><a class="btn btn-primary" href="#">Start an application {A}</a><a class="btn btn-ghost" href="#">Guarantor form</a></div></div>
</div></section>
<section class="section bg-cream"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Tenant fees</span><h2 class="h2">Permitted payments</h2><p class="lead">In line with the Tenant Fees Act 2019, these are the only payments we can take.</p></div></div>
<div class="table-scroll"><table class="fee-table"><thead><tr><th>Payment</th><th>Amount</th></tr></thead><tbody>
<tr><td>Holding deposit (per tenancy)</td><td>One week&rsquo;s rent</td></tr>
<tr><td>Security deposit (rent under £50,000 a year)</td><td>Five weeks&rsquo; rent</td></tr>
<tr><td>Unpaid rent (after 14 days)</td><td>Interest at 3% above Bank of England base rate</td></tr>
<tr><td>Lost keys or security devices</td><td>Reasonable cost of replacement</td></tr>
<tr><td>Variation of contract (tenant&rsquo;s request)</td><td>£50 inc. VAT</td></tr>
<tr><td>Change of sharer (tenant&rsquo;s request)</td><td>£50 inc. VAT</td></tr>
</tbody></table></div><p class="muted" style="font-size:.85rem;margin-top:14px">{PH('Wording to be checked by compliance provider')}</p></div></section>
<section class="section bg-navy on-dark" id="maintenance"><div class="wrap two-col">
  <div><span class="eyebrow">Maintenance</span><h2 class="h2" style="margin:16px 0 18px">Something <em class="accent">not right?</em></h2><p class="lead">Report a repair online and we&rsquo;ll get it booked in. For emergencies such as a gas leak, flooding or no heating in winter, call us straight away.</p>
  <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/phone.svg" alt="" width="24" height="24"></span><div><small>Office hours</small><a href="{TEL}">{PHONE}</a></div></div>
  <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/social/whatsapp.png" alt="" width="24" height="24"></span><div><small>WhatsApp</small><a href="{WA}">Message us with photos</a></div></div>
  <div class=\"ci-row\"><span class="ci-img"><img src="assets/img/topbar/fire.svg" alt="" width="24" height="24"></span><div><small>Gas emergency</small>National Gas Emergency Service: 0800 111 999</div></div></div>
  <form class="contact-form" data-demo style="background:#fff;color:var(--ink);border-radius:24px"><h3>Report a repair</h3>
    <div class="grid-2f"><div class="field"><label>Name</label><input required></div><div class="field"><label>Phone</label><input required></div></div>
    <div class="field"><label>Property address</label><input required></div>
    <div class="field"><label>Issue type</label><select><option>Plumbing / leak</option><option>Heating / hot water</option><option>Electrical</option><option>Appliance</option><option>Doors / windows / locks</option><option>Other</option></select></div>
    <div class="field"><label>Describe the problem</label><textarea></textarea></div>
    <div class="field"><label>Photos</label><input type="file" multiple></div>
    <button class="btn btn-primary" type="submit">Submit repair {A}</button></form>
</div></section>
{props_section(bg='bg-white')}
{faq_block([('How much deposit will I pay?','A security deposit of five weeks&rsquo; rent, protected in a government-approved scheme.'),('Can I have pets?','Under the Renters&rsquo; Rights Act you can request a pet and landlords can&rsquo;t unreasonably refuse. We&rsquo;ll guide you through it.'),('How long is the tenancy?','New tenancies are periodic (rolling) under the Renters&rsquo; Rights Act. We&rsquo;ll explain notice periods when you apply.'),('Do I need a guarantor?','Only if referencing shows you need one, for example students or if income is below the affordability threshold.')], bg='bg-cream')}
'''
page('tenants.html','Renting in Harrow | Tenant Information | Leafy Estates','Renting with Leafy Estates: apply for a property, tenant fees and report maintenance.', ten, 'tenants', True)

# ---- Property search ----
allp = PROPS + PROPS[:3]
search = f'''{phero('Homes to rent <em class="accent">&amp; buy</em>','Browse our latest homes across Harrow, Brent, Watford, Barnet and Hillingdon.',['Properties'],'p_semi',False,'Property search')}
<section class="bg-cream" style="padding-bottom:clamp(72px,10vw,120px)"><div class="wrap">
  <form class="filter-bar" onsubmit="return false">
    <div class="seg" data-tabs><button class="active" data-mode="rent">To rent</button><button data-mode="buy">To buy</button></div>
    <div class="field"><label>Location</label><input placeholder="Town, street or postcode" value="Harrow"></div>
    <div class="field"><label>Min beds</label><select><option>Any</option><option>1</option><option>2</option><option>3</option><option>4+</option></select></div>
    <div class="field"><label data-price-label>Max rent (pcm)</label><select><option>No max</option><option>£1,500</option><option>£2,000</option><option>£2,500</option><option>£3,500</option></select></div>
    <div class="field"><label>Type</label><select><option>Any</option><option>House</option><option>Flat</option><option>Room (HMO)</option></select></div>
    <button class="btn btn-primary">{ic('search')} Search</button>
  </form>
  <div class="results-head"><p style="margin:0;color:var(--muted)"><strong style="color:var(--navy)">24 properties</strong> to rent in Harrow &amp; surrounding areas</p>
  <div style="display:flex;gap:10px;align-items:center"><div class="field" style="margin:0"><select style="padding:10px 40px 10px 14px"><option>Newest first</option><option>Price high–low</option><option>Price low–high</option></select></div><div class="view-toggle"><button class="car-btn" aria-label="Grid">{ic('grid')}</button><button class="car-btn" aria-label="Map">{ic('map')}</button></div></div></div>
  <div class="props">{''.join(prop_card(p,'reveal') for p in allp)}</div>
  <p class="alto-note">Live listings and filters will be powered by the Alto feed. This page shows the design only.</p>
  <div class="pager"><a class="on" href="#">1</a><a href="#">2</a><a href="#">3</a><a href="#">{A}</a></div>
</div></section>
{cta_band('bg-white')}
'''
page('property-search.html','Houses &amp; Flats to Rent in Harrow | Leafy Estates','Browse homes to rent and buy across Harrow and North West London.', search, 'properties', True)

# ---- Property detail ----
detail = f'''<section class="bg-cream" style="padding:36px 0 0"><div class="wrap">
<nav class="crumbs" style="color:var(--muted);margin-bottom:22px"><a href="index.html">Home</a><span>/</span><a href="property-search.html">Properties</a><span>/</span>Northolt Road, South Harrow</nav>
<div class="gallery">{img('p_semi','','g-main')}{img('p_interior','')}{img('living','')}{img('hmo','')}<div class="g-more">{img('serviced','')}</div></div>
<div class="detail-grid">
  <div>
    <span class="prop-badge let" style="position:static;display:inline-block">To let · Available now</span>
    <h1 class="h2" style="color:var(--navy);margin:18px 0 6px">Northolt Road, <em class="accent">South Harrow HA2</em></h1>
    <p class="muted">3 bedroom semi-detached house · Unfurnished</p>
    <div class="key-facts"><div class=\"kf\">{icd('bed')}<strong>3</strong><small>Bedrooms</small></div><div class=\"kf\">{icd('bath')}<strong>2</strong><small>Bathrooms</small></div><div class=\"kf\">{icd('sofa')}<strong>2</strong><small>Receptions</small></div><div class=\"kf\">{icd('leaf')}<strong>C</strong><small>EPC rating</small></div></div>
    <div class="tabs-line"><a class="on" href="#desc">Description</a><a href="#features">Key features</a><a href="#floor">Floorplan</a><a href="#map">Map</a><a href="#epc">EPC</a></div>
    <div class="prose" id="desc"><p>A well-presented three bedroom 1930s semi-detached family home, moments from South Harrow station and the local shops on Northolt Road. The ground floor offers a bright through-lounge, a separate dining room and a modern fitted kitchen opening onto a private rear garden.</p><p>Upstairs are two generous double bedrooms, a single bedroom and a family bathroom, with a further shower room on the ground floor. Off-street parking for two cars. {PH('Listing text supplied by Alto')}</p>
    <h3 id="features">Key features</h3>{ticks(['Three bedrooms, two bathrooms','Private rear garden','Off-street parking for two cars','Close to South Harrow station (Piccadilly line)','Council tax band D','Deposit £2,711 (five weeks)'])}</div>
    <div class="map" id="map" style="margin-top:30px"><iframe title="Map" loading="lazy" src="https://www.google.com/maps?q=Northolt+Road,+South+Harrow&output=embed"></iframe></div>
  </div>
  <aside class="detail-side">
    <span class="prop-type">Rent</span><div class="prop-price" style="font-size:2.4rem;font-weight:300">£2,350 <small>pcm</small></div><p class="muted" style="font-size:.9rem">£542 pw · Deposit £2,711</p>
    <form data-demo style="margin-top:18px"><div class="field"><label>Name</label><input required></div><div class="field"><label>Phone</label><input required></div><div class="field"><label>Email</label><input type="email" required></div><div class="field"><label>Preferred viewing time</label><input placeholder="e.g. Saturday morning"></div>
    <button class="btn btn-primary" type="submit" style="width:100%">Book a viewing {A}</button></form>
    <div class="btn-row" style="margin-top:12px"><a class="btn btn-ghost btn-sm" style="flex:1" href="{TEL}">{ic('phone')} Call</a><a class="btn btn-ghost btn-sm" style="flex:1" href="{WA}">{ic('wa')} WhatsApp</a></div>
  </aside>
</div></div></section>
{props_section('Similar <em class="accent">properties</em>', PROPS[1:4], 'bg-white', 'You may also like')}
'''
page('property.html','3 Bed House to Rent, Northolt Road, South Harrow | Leafy Estates','Property details template.', detail, 'properties', False)

# ---- Areas hub ----
hub = f'''{phero('Areas <em class="accent">we cover</em>','Local lettings and property management across Harrow, Brent, Watford, Barnet and Hillingdon, all from our office in South Harrow.',['Areas'],'harrow',True,'Areas we cover')}
<section class="section bg-white"><div class="wrap two-col">
  <div><span class="eyebrow">Our patch</span><h2 class="h2" style="margin:16px 0 18px">North West London <em class="accent">&amp; Hertfordshire</em></h2><p class="lead">We work across five boroughs, with deep knowledge of the streets, schools, stations and rental demand in each.</p>
  <div class="borough-chips"><span class="chip on">Harrow</span><span class="chip">Brent</span><span class="chip">Watford</span><span class="chip">Barnet</span><span class="chip">Hillingdon</span></div></div>
  {map_block()}
</div></section>
{areas_section('bg-cream','Explore <em class="accent">our areas</em>','Guides to the neighbourhoods we know best, with typical rents and what tenants look for.')}
{props_section(bg='bg-white')}
{cta_band('bg-cream')}
'''
page('areas-we-cover.html','Areas We Cover | Harrow, Brent, Watford, Barnet, Hillingdon | Leafy Estates','Letting agents covering Harrow, Brent, Watford, Barnet and Hillingdon.', hub, 'areas', True)

AREA_DATA = {
 'harrow':('Harrow','harrow','HA1 · HA2 · HA3','Harrow combines historic Harrow on the Hill with excellent transport, top schools and a strong, steady rental market. Demand comes from young professionals commuting into central London and families drawn by schools and green space.',['Harrow-on-the-Hill (Metropolitan line, 25 min to Baker Street)','Harrow &amp; Wealdstone (Bakerloo, Overground, mainline)','St Ann&rsquo;s and St George&rsquo;s shopping centres','Outstanding state and independent schools'],'letting agents Harrow'),
 'south-harrow':('South Harrow','southharrow','HA2','Home to our office on South Hill Avenue, South Harrow offers good-value family homes, the Piccadilly line and quick access to the A40 and A312. It&rsquo;s popular with families and professionals alike.',['South Harrow station (Piccadilly line)','Northolt Road shops and restaurants','Roxeth and Alexandra Park','Easy access to Northwick Park Hospital'],'estate agents South Harrow'),
 'pinner':('Pinner','pinner','HA5','With its Tudor high street, leafy roads and highly rated schools, Pinner is one of the most sought-after areas in North West London. Larger family homes here let quickly to long-term tenants.',['Pinner station (Metropolitan line)','Historic High Street and weekly market','Pinner Memorial Park','Outstanding primary schools'],'letting agents Pinner'),
 'stanmore':('Stanmore','stanmore','HA7','At the end of the Jubilee line, Stanmore offers spacious detached homes, open green belt and a village feel, attracting families and executive tenants.',['Stanmore station (Jubilee line)','Stanmore Country Park and Common','The Broadway shops and cafés','Royal National Orthopaedic Hospital'],'letting agents Stanmore'),
 'kenton':('Kenton','kenton','HA3','Kenton&rsquo;s 1930s semis, good schools and two stations make it a reliable rental area with consistent demand from families and sharers.',['Kenton station (Bakerloo &amp; Overground)','Northwick Park station (Metropolitan)','Kenton Road shops and restaurants','Close to Northwick Park Hospital'],'letting agents Kenton'),
 'watford':('Watford','watford','WD17 · WD18 · WD24','Just outside London, Watford offers fast trains to Euston, a major town centre and Cassiobury Park. Strong demand from commuters and young professionals keeps voids low.',['Watford Junction (16 min to Euston)','Atria Watford shopping centre','Cassiobury Park','Watford General Hospital'],'letting agents Watford'),
}
for slug,(name,im,pc,blurb,points,kw) in AREA_DATA.items():
    body = f'''{phero(f'Letting agents in <em class="accent">{name}</em>', f'Local lettings, HMO and property management in {name} {pc}. Fully managed from 10% + VAT.', ['<a href="areas-we-cover.html">Areas</a>', name], im, True, f'{name} · {pc}')}
{trust()}
<section class="section bg-white"><div class="wrap two-col">
  <div class="reveal"><span class="eyebrow">Living in {name} {PH('Draft copy')}</span><h2 class="h2" style="margin:16px 0 18px">Why landlords and tenants <em class="accent">choose {name}</em></h2><p class="lead">{blurb}</p>{ticks(points)}<a class="btn btn-primary" href="book-a-valuation.html">Get a {name} rental valuation {A}</a></div>
  <div class="media-frame reveal d1">{img(im, name)}<div class="stamp"><div class="n">{pc.split(' ')[0]}</div><small>{name}</small></div></div>
</div></section>
<section class="section bg-navy on-dark"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Market snapshot</span><h2 class="h2">Renting in <em class="accent">{name}</em></h2></div><span style="color:rgba(255,255,255,.5);font-size:.85rem">{PH('Figures to be added')}</span></div>
<div class="stats"><div class="stat"><div class="n">£–</div><p>Average 2 bed rent (pcm)</p></div><div class="stat"><div class="n">£–</div><p>Average 3 bed rent (pcm)</p></div><div class="stat"><div class="n">– days</div><p>Average time to let</p></div><div class="stat"><div class="n">–%</div><p>Typical gross yield</p></div></div></div></section>
{props_section(f'Properties in <em class="accent">{name}</em>', PROPS[:3], 'bg-cream')}
{packages('bg-white')}
{faq_block([(f'How much rent can I get in {name}?', f'It depends on size, condition and exact location. Book a free valuation for an accurate figure based on recent lets in {name}.'),(f'Do you have an office near {name}?','Our office is at 68 South Hill Avenue, Harrow HA2 0NH, and our team covers ' + name + ' every day.'),('What areas nearby do you cover?','Harrow, South Harrow, Pinner, Stanmore, Kenton, Wembley, Watford, Edgware, Uxbridge and the wider Brent, Barnet and Hillingdon areas.')], bg='bg-cream')}
{areas_section('bg-white','Other areas <em class="accent">we cover</em>','')}
'''
    page(f'{slug}.html', f'{kw.title()} | Leafy Estates', f'Local {kw}. Lettings, HMO and property management from 10% + VAT.', body, 'areas', True)

# ---- About ----
about = f'''{phero('Life is where <em class="accent">the home is</em>','Leafy Estates is an independent letting and estate agency in South Harrow, built on personal service and a passion for property.',['About us'],'office',False,'About Leafy Estates')}
<section class="section bg-white"><div class="wrap two-col">
  <div class="reveal"><span class="eyebrow">Our story {PH('Draft copy')}</span><h2 class="h2" style="margin:16px 0 18px">Growth <em class="accent">and home</em></h2>
  <p class="lead">Our logo brings together a leaf and a house, a symbol of growth and home. It sums up what we do: help landlords grow and help tenants find somewhere they&rsquo;re happy to live.</p>
  <p class="muted">Leafy is a residential property agency in North West London, known for property sourcing, lettings and HMO management. Our personal service, backed by modern technology, keeps things efficient and our clients happy. We also manage short-term lets and work with assisted living providers, reflecting our commitment to diverse housing solutions.</p>
  <div class="btn-row" style="margin-top:24px"><a class="btn btn-primary" href="contact-us.html">Get in touch {A}</a><a class="btn btn-ghost" href="#team">Meet the team</a></div></div>
  <div class="media-frame reveal d1">{img('office','Leafy Estates office')}<div class="stamp"><img src="assets/img/logo/emblem-blue.png" alt="" style="width:52px"></div></div>
</div></section>
<section class="section bg-cream"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Our values</span><h2 class="h2">What we <em class="accent">stand for</em></h2></div></div>
{features([('users','Personal','A named contact who knows you and your property.'),('shield','Compliant','Every certificate, deposit and notice done right, every time.'),('eye','Transparent','Clear fees, honest valuations and regular reporting.'),('pin','Local','Rooted in South Harrow, working across five boroughs.'),('bolt','Responsive','We answer the phone, reply on WhatsApp and fix things fast.'),('leaf','Growing together','Long-term relationships with landlords, tenants and partners.')])}</div></section>
{team_section('bg-white', 8)}
<section class="section-sm bg-cream"><div class="wrap"><div class="sec-head stack"><span class="eyebrow">Accreditations &amp; protection</span><h2 class="h2" style="margin-top:12px">Your money and property, <em class="accent">protected</em></h2><p class="lead">Scheme names and certificates to be confirmed by Leafy. {PH('To confirm')}</p></div>
<div style="display:flex;gap:14px;flex-wrap:wrap">{accred_row(light=True)}</div></div></section>
<div id="reviews">{reviews_section('bg-white')}</div>
{contact_block('bg-cream')}
'''
page('about-us.html','About Leafy Estates | Letting Agents in South Harrow','Independent letting and estate agency in South Harrow. Meet the team behind Leafy Estates.', about, 'about', True)

# ---- Contact ----
contact = f'''{phero('Get in <em class="accent">touch</em>','Call, WhatsApp, email or pop into our office on South Hill Avenue. We&rsquo;re here six days a week.',['Contact'],None,False,'Contact us')}
<section class="bg-cream" style="padding-bottom:clamp(72px,10vw,120px)"><div class="wrap">
  <div class="stats" style="margin-bottom:28px">
    <a class="stat" href="{TEL}">{icd('phone','style=\"width:30px;height:26px;color:var(--sage-600)"')}<div class="n" style="font-size:1.5rem;margin-top:14px">{PHONE}</div><p>Call us</p></a>
    <a class="stat" href="{WA}">{icd('wa','style=\"width:30px;height:26px;color:var(--sage-600)"')}<div class="n" style="font-size:1.5rem;margin-top:14px">WhatsApp</div><p>{PHONE}</p></a>
    <a class="stat" href="mailto:{EMAIL}">{icd('mail','style=\"width:30px;height:26px;color:var(--sage-600)"')}<div class="n" style="font-size:1.2rem;margin-top:14px;word-break:break-all">{EMAIL}</div><p>Email us</p></a>
    <div class="stat">{icd('pin','style=\"width:30px;height:26px;color:var(--sage-600)"')}<div class="n" style="font-size:1.5rem;margin-top:14px">HA2 0NH</div><p>68 South Hill Avenue, Harrow</p></div>
  </div>
</div>
{contact_block('bg-cream').replace('class="section bg-cream"','class="bg-cream"',1)}
</section>
<section class="section-sm bg-white"><div class="wrap">{map_block()}</div></section>
'''
page('contact-us.html','Contact Leafy Estates | 0208 150 1988 | South Harrow','Contact Leafy Estates, 68 South Hill Avenue, Harrow HA2 0NH. Call or WhatsApp 0208 150 1988.', contact, 'contact', False)

# ---- Guides ----
guides = f'''{phero('Guides <em class="accent">&amp; news</em>','Practical advice for landlords and tenants in Harrow and North West London.',['Guides'],None,False,'Guides')}
<section class="bg-cream" style="padding-bottom:clamp(72px,10vw,120px)"><div class="wrap">
  <div class="borough-chips" style="margin:0 0 40px"><span class="chip on">All</span><span class="chip">Landlords</span><span class="chip">Tenants</span><span class="chip">Compliance</span><span class="chip">HMO</span><span class="chip">Local news</span></div>
  <a href="#" class="featured-prop reveal" style="margin-bottom:40px"><div class="fp-img">{img('flatlay','')}</div><div class="fp-body"><span class="p-cat eyebrow">Featured guide</span><h2 class="h2" style="color:var(--navy);margin:14px 0">The Renters&rsquo; Rights Act: <em class="accent">a landlord&rsquo;s guide</em></h2><p class="muted">Section 21 is ending and every tenancy is becoming periodic. Here&rsquo;s what changes, when, and what Harrow landlords should do now.</p><span class="link-arrow" style="align-self:flex-start;color:var(--navy)">Read the guide {A}</span></div></a>
  <div class="posts">{''.join(f'<a href="#" class="post reveal d{i%3}"><div class="p-img">{img(im,t)}</div><span class="p-cat">{c}</span><h3>{t}</h3><p>{d}</p><span class="link-arrow">Read more {A}</span></a>' for i,(im,c,t,d) in enumerate(POSTS + [('keys','Landlords','Switching letting agent: how it works','What happens to your tenant, deposit and paperwork when you move to a new agent.'),('tenants','Tenants','Your first rental in Harrow: a checklist','From referencing to deposits, what to expect when renting for the first time.'),('watford','Local news','Watford rental market update','Rents, demand and the most popular streets this quarter.')]))}</div>
  <div class="pager"><a class="on" href="#">1</a><a href="#">2</a><a href="#">{A}</a></div>
</div></section>
'''
page('guides.html','Landlord &amp; Tenant Guides | Leafy Estates','Practical lettings guides for landlords and tenants in Harrow.', guides, '', False)
print('built')
