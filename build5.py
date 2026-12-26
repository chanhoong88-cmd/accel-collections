# Header button: "Reserve" (jumps to the enquiry form) -> "Book now" (online booking engine).
# Runs after build4.py; edits the built pages in out/. Fails the build if the button is not found,
# so the live site is never left half-changed.
# Residence and gallery pages deep-link to the matching residence on the booking engine.
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
BOOK = 'https://booknow.accelgroup.asia/book'
SLUGS = ('the-mansion', 'villa-dani', 'rompin-house')
anchor = re.compile(r'<a\b([^>]*?)\bhref="[^"]*"( [^>]*)?>(\s*)(?:Reserve|Book now)(\s*)</a>', re.I)

def page_slug(path):
    rel = os.path.relpath(os.path.dirname(path), OUT)
    top = rel.split(os.sep)[0] if rel != '.' else ''
    return top if top in SLUGS else ''

def book_href(path):
    slug = page_slug(path)
    return BOOK + (f'?residence={slug}' if slug else '')

total = 0; index_done = False
for root, _, files in os.walk(OUT):
    for f in files:
        if not f.endswith('.html'):
            continue
        p = os.path.join(root, f)
        t = open(p, encoding='utf-8').read()
        m = re.search(r'<header\b.*?</header>', t, re.S | re.I)
        if not m:
            continue
        head = m.group(0)
        url = book_href(p)
        def repl(a, url=url):
            extra = a.group(2) or ''
            return f'<a{a.group(1)}href="{url}"{extra}>{a.group(3)}Book now{a.group(4)}</a>'
        new_head, n = anchor.subn(repl, head, count=1)
        if n:
            open(p, 'w', encoding='utf-8').write(t[:m.start()] + new_head + t[m.end():])
            total += n
            if os.path.relpath(p, OUT) == 'index.html':
                index_done = True
print(f'header button updated on {total} page(s)')
if not index_done:
    print('BOOK NOW PATCH FAILED: header Reserve button not found on index.html'); sys.exit(1)
