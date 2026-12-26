# Meta Pixel 1894130598176856 on every built page, alongside GA4.
# Runs last. Safe to re-run: pages that already contain the pixel id are skipped.
# Residence pages also fire ViewContent with the residence name and slug.
import os, glob, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
PIXEL_ID = '1894130598176856'
PIXEL = (
    '<!-- Meta Pixel Code -->\n'
    '<script>\n'
    "!function(f,b,e,v,n,t,s)\n"
    '{if(f.fbq)return;n=f.fbq=function(){n.callMethod?\n'
    'n.callMethod.apply(n,arguments):n.queue.push(arguments)};\n'
    "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';\n"
    "n.queue=[];t=b.createElement(e);t.async=!0;\n"
    't.src=v;s=b.getElementsByTagName(e)[0];\n'
    "s.parentNode.insertBefore(t,s)}(window, document,'script',\n"
    "'https://connect.facebook.net/en_US/fbevents.js');\n"
    "fbq('init', '" + PIXEL_ID + "');\n"
    "fbq('track', 'PageView');\n"
    '</script>\n'
    '<!-- End Meta Pixel Code -->\n'
)
NOSCRIPT = (
    '<noscript><img height="1" width="1" style="display:none" '
    'src="https://www.facebook.com/tr?id=' + PIXEL_ID + '&ev=PageView&noscript=1" alt=""></noscript>\n'
)
VIEW = {
    'the-mansion': 'The Mansion',
    'villa-dani': 'Villa Dani',
    'rompin-house': 'Rompin House',
}

pages = sorted(glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True))
if not pages:
    print('build14 FAILED: no HTML pages in out/')
    sys.exit(1)

n = 0
for p in pages:
    html = open(p, encoding='utf-8').read()
    if PIXEL_ID in html:
        continue
    i = html.lower().rfind('</head>')
    if i == -1:
        print('build14 FAILED: </head> not found in', os.path.relpath(p, OUT))
        sys.exit(1)
    snippet = PIXEL
    rel = os.path.relpath(p, OUT).replace('\\', '/')
    slug = rel.split('/')[0] if '/' in rel and rel.endswith('/index.html') and rel.count('/') == 1 else ''
    if slug in VIEW:
        snippet += (
            "<script>fbq('track', 'ViewContent', {"
            "content_name:'" + VIEW[slug] + "',content_ids:['" + slug + "'],content_type:'product'"
            '});</script>\n'
        )
    html = html[:i] + snippet + html[i:]
    m = re.search(r'<body\b[^>]*>', html, re.I)
    if not m:
        print('build14 FAILED: <body> not found in', os.path.relpath(p, OUT))
        sys.exit(1)
    html = html[:m.end()] + '\n' + NOSCRIPT + html[m.end():]
    open(p, 'w', encoding='utf-8').write(html)
    n += 1

for p in pages:
    html = open(p, encoding='utf-8').read()
    rel = os.path.relpath(p, OUT)
    if html.count(PIXEL_ID) < 2:
        print('build14 FAILED:', rel, 'is missing the Meta Pixel')
        sys.exit(1)
    if "fbq('init', '" + PIXEL_ID + "')" not in html or "fbq('track', 'PageView')" not in html:
        print('build14 FAILED:', rel, 'is missing Pixel init/PageView')
        sys.exit(1)
    if 'googletagmanager.com/gtag/js' not in html:
        print('build14 FAILED: Google tag missing on', rel)
        sys.exit(1)

print('build14: Meta Pixel added to', n, 'page(s); present on', len(pages), 'page(s)')
