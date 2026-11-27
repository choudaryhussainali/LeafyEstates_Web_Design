"""Build the public preview: only the listed pages are published.
Links to unpublished pages are neutralised so nothing 404s."""
import os, re, shutil, sys
SRC, OUT = '.', '_site'
PUBLISH = ['index.html', 'about-us.html', 'contact-us.html']
shutil.rmtree(OUT, ignore_errors=True)
shutil.copytree('assets', os.path.join(OUT, 'assets'))
pat = re.compile(r'href="([a-z0-9-]+\.html)(#[^"]*)?"')
def fix(m):
    page, frag = m.group(1), m.group(2) or ''
    return m.group(0) if page in PUBLISH else 'href="#" data-soon="1"'
for p in PUBLISH:
    html = open(os.path.join(SRC, p), encoding='utf-8').read()
    html = pat.sub(fix, html)
    open(os.path.join(OUT, p), 'w', encoding='utf-8').write(html)
open(os.path.join(OUT, '.nojekyll'), 'w').close()
print('Published:', ', '.join(PUBLISH))
