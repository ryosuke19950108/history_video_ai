#!/usr/bin/env python3
"""Fetch a Library of Congress Prints & Photographs item (no known restrictions / PD) → raw_orig/<key>.jpg + raw/<key>.jpg (≤2400 px, q90), log SOURCES.jsonl.
  python3 tools/loc_fetch.py <key> <loc item id> [x0,y0,x1,y1 crop fractions] [--tif] [--note "..."]
  Uses the largest JPEG; with --tif (or when the largest JPEG is < 1400 px wide) downloads the master TIFF (stereographs: crop one half)."""
import io, json, os, sys, time, urllib.request, urllib.error
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)'}
FILM = '/home/user/history_video_ai/films/shirakawa'; W = '/home/user/shirakawa_work'
def get(u):
    for k in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300).read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 502, 503): raise
            time.sleep(20 * (k + 1))
    raise SystemExit('LoC busy: ' + u)
args = sys.argv[1:]; note = ''; tif = '--tif' in args; args = [a for a in args if a != '--tif']
if '--note' in args: i = args.index('--note'); note = args[i + 1]; del args[i:i + 2]
key, lid = args[0], args[1]; crop = [float(v) for v in args[2].split(',')] if len(args) > 2 else None
d = json.loads(get(f'https://www.loc.gov/item/{lid}/?fo=json')); it = d['item']
rights = it.get('rights_advisory') or ''; rights = rights[0] if isinstance(rights, list) else rights
if not any(s in rights for s in ('No known restrictions', 'public domain', 'No known copyright')): sys.exit(f'✗ {lid}: rights "{rights[:80]}"')
files = [f for r in d['resources'] for fs in r['files'] for f in fs]
jp = sorted([f for f in files if f.get('mimetype') == 'image/jpeg'], key=lambda f: f.get('width') or 0)
tf = [f for f in files if f.get('mimetype') == 'image/tiff']
if os.path.exists(f'{W}/raw_orig/{key}.jpg'): im = Image.open(f'{W}/raw_orig/{key}.jpg').convert('RGB')
else:
    if (tif or not jp or (jp[-1].get('width') or 0) < 1400) and tf: b = get(tf[0]['url'])
    else: b = get(jp[-1]['url'])
    im = Image.open(io.BytesIO(b)).convert('RGB'); o = im.copy(); o.thumbnail((4000, 4000)); o.save(f'{W}/raw_orig/{key}.jpg', quality=92)
if crop: w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
im.thumbnail((2400, 2400), Image.LANCZOS); im.save(f'{W}/raw/{key}.jpg', quality=90)
who = '; '.join(it.get('contributor_names') or []) or ''
date = it.get('date') or ''
rec = {'name': f'raw/{key}.jpg', 'source': f"Library of Congress {lid}: {it.get('title','')} ({date})" + (f' {note}' if note else ''), 'page': f'https://www.loc.gov/item/{lid}/',
       'license': 'パブリックドメイン（LoC: ' + rights.split('.')[0] + '; 1929年以前の出版）', 'author': who,
       'credit': f"画像：{(who.split(',')[0] + '・') if who else ''}米国議会図書館（パブリックドメイン）", 'fetched': '2027-01-01'}
p = f'{FILM}/SOURCES.jsonl'; lines = [l for l in open(p, encoding='utf-8')] if os.path.exists(p) else []
lines = [l for l in lines if json.loads(l)['name'] != rec['name']] + [json.dumps(rec, ensure_ascii=False) + '\n']
open(p, 'w', encoding='utf-8').writelines(lines); print('✓', key, im.size, rec['source'][:90]); time.sleep(2)
