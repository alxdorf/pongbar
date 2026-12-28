#!/usr/bin/env python3
"""Build demo/index.html as a single self-contained file (CSS + images inlined as data URIs)
from demo/index.external.html (the version that links ../assets/*)."""
import base64, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEMO = os.path.join(ROOT, 'demo')
ASSETS = os.path.join(ROOT, 'assets')

def data_uri(name):
    p = os.path.join(ASSETS, name)
    ext = os.path.splitext(name)[1].lower()
    mime = {'.webp': 'image/webp', '.png': 'image/png', '.gif': 'image/gif', '.svg': 'image/svg+xml'}[ext]
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())

html = open(os.path.join(DEMO, 'index.external.html'), encoding='utf-8').read()

# 1) inline the two stylesheets (their url("*.webp") -> data URIs)
for bid in ('3x', '2x'):
    css = open(os.path.join(ASSETS, 'pongbar-%s.css' % bid), encoding='utf-8').read()
    for m in sorted(set(re.findall(r'url\("([^"]+)"\)', css))):
        css = css.replace('url("%s")' % m, 'url("%s")' % data_uri(m))
    tag = '<link rel="stylesheet" href="../assets/pongbar-%s.css">' % bid
    assert tag in html, tag
    html = html.replace(tag, '<style>\n' + css + '\n</style>')

# 2) inline <img src="../assets/*.webp">
def repl_img(m):
    return m.group(1) + data_uri(os.path.basename(m.group(2))) + m.group(3)
html = re.sub(r'(<img[^>]+src=")\.\./assets/([^"]+\.(?:webp|png|gif))(")', repl_img, html)

out = os.path.join(DEMO, 'index.html')
open(out, 'w', encoding='utf-8').write(html)
print('built', out, round(os.path.getsize(out) / 1024), 'KB (self-contained)')
