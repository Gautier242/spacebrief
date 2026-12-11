#!/usr/bin/env python3
"""Open every external link in index.html and report its HTTP status (run before each publish)."""
import re, sys, urllib.request, concurrent.futures as cf
from pathlib import Path
urls = sorted(set(re.findall(r'href="(https?://[^"]+)"', Path(__file__).with_name("index.html").read_text())))
def get(u):
    req = urllib.request.Request(u.replace("&amp;", "&"), headers={"User-Agent": "Mozilla/5.0 (Macintosh) link-check"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r: return u, r.status
    except Exception as e: return u, getattr(e, "code", type(e).__name__)
with cf.ThreadPoolExecutor(8) as ex: res = list(ex.map(get, urls))
bad = [(u, s) for u, s in res if s != 200]
for u, s in bad: print(s, u)
print(f"{len(urls)} links, {len(urls)-len(bad)} OK, {len(bad)} not 200")
sys.exit(1 if bad else 0)
