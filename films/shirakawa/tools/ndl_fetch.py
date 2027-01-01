#!/usr/bin/env python3
"""Download one NDL Digital Collections page (PDM / copyright-expired only) via IIIF, optional crop, log to SOURCES.jsonl.
  python3 tools/ndl_fetch.py <key> <pid> <page> [x0,y0,x1,y1 as fractions] [--note "plate title"]
  → /home/user/shirakawa_work/raw_orig/<key>.jpg (full page) and raw/<key>.jpg (cropped, long side ≤2400, q90)"""
import io, json, sys, time, urllib.request, urllib.error
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)'}
def fetchr(u):   # NDL answers 503 when busy: back off and retry
    import time
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 502, 503): raise
            time.sleep(15 * (k + 1))
    raise SystemExit('NDL busy: ' + u)
FILM = '/home/user/history_video_ai/films/shirakawa'; W = '/home/user/shirakawa_work'
def get(u): return fetchr(u)
args = [x for x in sys.argv[1:] if x not in ('--refetch', '--photo')]; note = ''; auto = '--auto' in args
args = [x for x in args if x != '--auto']; rot = 0; AUTO_T = 200
if '--rot' in args: i = args.index('--rot'); rot = int(args[i + 1]); del args[i:i + 2]
if '--t' in args: i = args.index('--t'); AUTO_T = int(args[i + 1]); del args[i:i + 2]
if '--note' in args: i = args.index('--note'); note = args[i + 1]; del args[i:i + 2]
key, pid, page = args[0], args[1], int(args[2]); crop = [float(v) for v in args[3].split(',')] if len(args) > 3 else None
m = json.loads(get(f'https://dl.ndl.go.jp/api/iiif/{pid}/manifest.json')); md = {x['label']: x['value'] for x in m['metadata']}
acc = md.get('Access Restrictions', '')
if acc not in ('PDM', 'インターネット公開（保護期間満了）'): sys.exit(f'✗ {pid}: access {acc}')
import os
if os.path.exists(f'{W}/raw_orig/{key}.jpg') and '--refetch' not in sys.argv: raw = open(f'{W}/raw_orig/{key}.jpg', 'rb').read()
else: raw = get(f'https://dl.ndl.go.jp/api/iiif/{pid}/R{page:07d}/full/full/0/default.jpg'); open(f'{W}/raw_orig/{key}.jpg', 'wb').write(raw)
im = Image.open(io.BytesIO(raw)).convert('RGB')
if crop: w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
if auto:   # trim to the plate: rows/cols where enough pixels are darker than the paper (ignores thin binding lines and stray specks)
    import numpy as np
    a = np.asarray(im.convert('L')) < AUTO_T; h, w = a.shape
    cols = np.where(a.mean(0) > 0.06)[0]; rows = np.where(a.mean(1) > 0.06)[0]
    if len(cols) and len(rows):
        im = im.crop((max(0, cols[0] - 4), max(0, rows[0] - 4), min(w, cols[-1] + 4), min(h, rows[-1] + 4)))
if '--photo' in sys.argv:   # find the halftone photo plate on a text page: blurred dark block, longest run of dense rows/cols
    import numpy as np
    from PIL import ImageFilter
    sm = im.convert('L'); sc = 600 / max(sm.size); sm = sm.resize((int(sm.width * sc), int(sm.height * sc))).filter(ImageFilter.GaussianBlur(6))
    a = np.asarray(sm) < 175
    def run(v, t):
        best = (0, 0); s = None
        for i, x in enumerate(list(v > t) + [False]):
            if x and s is None: s = i
            if not x and s is not None:
                if i - s > best[1] - best[0]: best = (s, i)
                s = None
        return best
    c0, c1 = run(a.mean(0), 0.25); r0, r1 = run(a[:, c0:c1].mean(1), 0.5); c0, c1 = run(a[r0:r1].mean(0), 0.5)
    pad = 2 / sc; im = im.crop((int(c0 / sc + pad), int(r0 / sc + pad), int(c1 / sc - pad), int(r1 / sc - pad)))
if rot: im = im.rotate(rot, expand=True)
im.thumbnail((2400, 2400), Image.LANCZOS); im.save(f'{W}/raw/{key}.jpg', quality=90)
title = m['label']; who = md.get('Creator', '') or md.get('Publisher', '')
rec = {'name': f'raw/{key}.jpg', 'source': f"国立国会図書館デジタルコレクション info:ndljp/pid/{pid} コマ{page}: {title}（{md.get('Publisher','')} {md.get('Publication Date','')}）" + (f' {note}' if note else ''),
       'page': f'https://dl.ndl.go.jp/pid/{pid}/1/{page}', 'license': 'パブリックドメイン（NDL「PDM」：保護期間満了）', 'author': who,
       'credit': f"画像：{(who + '・') if who else ''}国立国会図書館デジタルコレクション（パブリックドメイン）", 'fetched': '2027-01-01'}
lines = [l for l in open(f'{FILM}/SOURCES.jsonl', encoding='utf-8')] if __import__('os').path.exists(f'{FILM}/SOURCES.jsonl') else []
lines = [l for l in lines if json.loads(l)['name'] != rec['name']] + [json.dumps(rec, ensure_ascii=False) + '\n']
open(f'{FILM}/SOURCES.jsonl', 'w', encoding='utf-8').writelines(lines); print('✓', key, im.size, title); time.sleep(1)
