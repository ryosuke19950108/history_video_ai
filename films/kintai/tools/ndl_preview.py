#!/usr/bin/env python3
"""Thumbnail sheet of NDL Digital pages for choosing plates.
  python3 tools/ndl_preview.py <pid> <first> <last> <out.jpg>"""
import io, json, sys, time, urllib.request, urllib.error
from PIL import Image, ImageDraw
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)'}
def fetchr(u):   # NDL answers 503 when busy: back off and retry
    import time
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 502, 503): raise
            time.sleep(15 * (k + 1))
    raise SystemExit('NDL busy: ' + u)
pid, a, b, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
tiles = []
for p in range(a, b + 1):
    u = f'https://dl.ndl.go.jp/api/iiif/{pid}/R{p:07d}/full/360,/0/default.jpg'
    try:
        im = Image.open(io.BytesIO(fetchr(u))).convert('RGB')
    except Exception as e:
        print('skip', p, e); continue
    im.thumbnail((360, 360)); t = Image.new('RGB', (370, 390), 'white'); t.paste(im, (5, 25))
    ImageDraw.Draw(t).text((5, 5), str(p), fill='red'); tiles.append(t); time.sleep(0.5)
cols = 6; rows = (len(tiles) + cols - 1) // cols
S = Image.new('RGB', (cols * 370, rows * 390), 'white')
for i, t in enumerate(tiles): S.paste(t, ((i % cols) * 370, (i // cols) * 390))
S.save(out, quality=80); print(out, len(tiles))
