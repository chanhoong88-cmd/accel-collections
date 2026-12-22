# Google Ads "WhatsApp click" conversion (AW-18573607023/hs14CK3Jr8wdEO-Ay5hF)
# plus a GA4 whatsapp_click event. Runs last in the Vercel build.
# Adds the click-tracking snippet before </body> on every built page.
# Does not load gtag again: every page already has AW-18573607023 and G-XQ0707P9BD.
# Safe to re-run: pages that already contain the conversion label are skipped.
import os, glob, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
SEND_TO = 'AW-18573607023/hs14CK3Jr8wdEO-Ay5hF'
LABEL = 'hs14CK3Jr8wdEO-Ay5hF'
GTAG_MARK = 'googletagmanager.com/gtag/js'
SNIPPET = open(os.path.join(HERE, 'whatsapp-conversion.html'), encoding='utf-8').read()
if SEND_TO not in SNIPPET:
    print('build12 FAILED: conversion snippet is missing', SEND_TO)
    sys.exit(1)

pages = sorted(glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True))
if not pages:
    print('build12 FAILED: no HTML pages in out/')
    sys.exit(1)

n = 0
for p in pages:
    html = open(p, encoding='utf-8').read()
    if GTAG_MARK not in html:
        print('build12 FAILED: Google tag missing on', os.path.relpath(p, OUT))
        sys.exit(1)
    if LABEL in html:
        continue
    i = html.lower().rfind('</body>')
    if i == -1:
        print('build12 FAILED: </body> not found in', os.path.relpath(p, OUT))
        sys.exit(1)
    html = html[:i] + SNIPPET + html[i:]
    open(p, 'w', encoding='utf-8').write(html)
    n += 1

for p in pages:
    html = open(p, encoding='utf-8').read()
    count = html.count(SEND_TO)
    if count != 1:
        print('build12 FAILED:', os.path.relpath(p, OUT), 'has', count, 'occurrence(s) of', SEND_TO)
        sys.exit(1)
    if html.count(GTAG_MARK) != 1:
        print('build12 FAILED: expected one Google tag loader on', os.path.relpath(p, OUT))
        sys.exit(1)

print('build12: WhatsApp conversion snippet added to', n, 'page(s); present on', len(pages), 'page(s)')
