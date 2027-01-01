#!/usr/bin/env python3
"""Fetch CC0 museum images (AIC / Cleveland / Met objects / Smithsonian) → raw_orig/<key>.jpg + raw/<key>.jpg (≤2400 px, q90), log SOURCES.jsonl.
  python3 tools/museum_fetch.py <key> aic:<id>|cma:<id>|met:<objectID>[:n] [crop x0,y0,x1,y1 fractions] [--rot deg]"""
import io, json, os, sys, urllib.request, urllib.error
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)', 'AIC-User-Agent': 'history-video-ai/0.1'}
FILM = '/home/user/history_video_ai/films/kintai'; W = '/home/user/kintai_work'
def get(u, raw=False):
    b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read(); return b if raw else json.loads(b)
args = sys.argv[1:]; rot = 0
if '--rot' in args: i = args.index('--rot'); rot = int(args[i + 1]); del args[i:i + 2]
key, spec = args[0], args[1]; crop = [float(v) for v in args[2].split(',')] if len(args) > 2 else None
src, _, oid = spec.partition(':')
if src == 'aic':
    o = get(f'https://api.artic.edu/api/v1/artworks/{oid}?fields=id,title,artist_title,image_id,is_public_domain,main_reference_number,date_display')['data']
    if not o['is_public_domain']: sys.exit('✗ not PD')
    url = f"https://www.artic.edu/iiif/2/{o['image_id']}/full/1686,/0/default.jpg"; who = o.get('artist_title') or ''
    rec = dict(source=f"Art Institute of Chicago {o.get('main_reference_number','')}: {o['title']} ({o.get('date_display','')})", page=f'https://www.artic.edu/artworks/{oid}',
               license='CC0 (AIC public domain)', author=who, credit=f"画像：{(who + '・') if who else ''}シカゴ美術館（CC0）")
elif src == 'cma':
    o = get(f'https://openaccess-api.clevelandart.org/api/artworks/{oid}')['data']
    if o.get('share_license_status') != 'CC0': sys.exit('✗ not CC0')
    im_ = o['images']; url = (im_.get('print') or im_.get('web'))['url']
    who = ((o.get('creators') or [{}])[0].get('description') or '').split(' (')[0]
    rec = dict(source=f"Cleveland Museum of Art {o['accession_number']}: {o['title']} ({o.get('creation_date','')})", page=o.get('url'),
               license='CC0 (Cleveland Museum of Art Open Access)', author=who, credit=f"画像：{(who + '・') if who else ''}クリーブランド美術館（CC0）")
elif src == 'met':
    oid, _, n = oid.partition(':'); n = int(n or 0)
    o = get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}')
    if not o.get('isPublicDomain'): sys.exit('✗ not OA')
    url = (o['primaryImage'] if n == 0 else o['additionalImages'][n - 1]).replace(' ', '%20'); who = o.get('artistDisplayName') or ''
    rec = dict(source=f"The Metropolitan Museum of Art {o.get('accessionNumber','')}: {o['title']} ({o.get('objectDate','')})", page=o.get('objectURL'),
               license='CC0 (Met Open Access)', author=who, credit=f"画像：{(who + '・') if who else ''}メトロポリタン美術館（CC0）")
else: sys.exit('unknown source')
if os.path.exists(f'{W}/raw_orig/{key}.jpg'): b = open(f'{W}/raw_orig/{key}.jpg', 'rb').read()
else:
    try: b = get(url, raw=True)
    except urllib.error.HTTPError as e:
        if src != 'aic' or e.code != 403: raise
        b = get(url.replace('/full/1686,/', '/full/843,/'), raw=True)
    open(f'{W}/raw_orig/{key}.jpg', 'wb').write(b)
im = Image.open(io.BytesIO(b)).convert('RGB')
if crop: w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
if rot: im = im.rotate(rot, expand=True)
im.thumbnail((2400, 2400), Image.LANCZOS); im.save(f'{W}/raw/{key}.jpg', quality=90)
rec = {'name': f'raw/{key}.jpg', **rec, 'fetched': '2027-01-01'}; rec = {k: rec[k] for k in ('name', 'source', 'page', 'license', 'author', 'credit', 'fetched')}
p = f'{FILM}/SOURCES.jsonl'; lines = [l for l in open(p, encoding='utf-8')] if os.path.exists(p) else []
lines = [l for l in lines if json.loads(l)['name'] != rec['name']] + [json.dumps(rec, ensure_ascii=False) + '\n']
open(p, 'w', encoding='utf-8').writelines(lines); print('✓', key, im.size, rec['source'][:80])
