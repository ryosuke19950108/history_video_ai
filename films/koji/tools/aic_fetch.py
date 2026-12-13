#!/usr/bin/env python3
"""Download Art Institute of Chicago public-domain images (CC0) via IIIF and log them to SOURCES.jsonl.
  python tools/aic_fetch.py <key> <artwork id> ... → raw/<key>.jpg (≤1686 px wide, the size AIC serves openly)"""
import json, sys, time, urllib.request
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)', 'AIC-User-Agent': 'history-video-ai/0.1'}
def get(u, raw=False):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: b = r.read()
    return b if raw else json.loads(b)
a = sys.argv[1:]
for key, aid in zip(a[::2], a[1::2]):
    o = get(f'https://api.artic.edu/api/v1/artworks/{aid}?fields=id,title,artist_title,image_id,is_public_domain,main_reference_number')['data']
    if not o['is_public_domain']: sys.exit(f'✗ {aid}: not public domain')
    open(f'raw/{key}.jpg', 'wb').write(get(f"https://www.artic.edu/iiif/2/{o['image_id']}/full/1686,/0/default.jpg", raw=True))
    who = o.get('artist_title') or ''
    rec = {'name': f'raw/{key}.jpg', 'source': f"Art Institute of Chicago {o.get('main_reference_number','')}: {o['title']}", 'page': f'https://www.artic.edu/artworks/{aid}',
           'license': 'CC0 (public domain)', 'author': who, 'credit': f"画像：{(who + '・') if who else ''}シカゴ美術館（CC0）", 'fetched': time.strftime('%Y-%m-%d')}
    open('SOURCES.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n'); print('✓', key, o['title'][:60]); time.sleep(1)
