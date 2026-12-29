#!/usr/bin/env python3
"""Download Metropolitan Museum Open Access images (CC0 / public domain only) and log them to SOURCES.jsonl.
  python tools/met_fetch.py <key> <objectID>[:<n>] ...   (n = 0 primary image, 1.. additionalImages) → raw/<key>.jpg"""
import json, sys, time, urllib.request
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)'}
def get(u, raw=False):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120) as r: b = r.read()
    return b if raw else json.loads(b)
a = sys.argv[1:]
for key, spec in zip(a[::2], a[1::2]):
    oid, _, n = spec.partition(':'); n = int(n or 0)
    o = get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}')
    if not o.get('isPublicDomain'): sys.exit(f'✗ {oid}: not Open Access')
    url = o['primaryImage'] if n == 0 else o['additionalImages'][n - 1]; url = url.replace(' ', '%20')
    open(f'raw/{key}.jpg', 'wb').write(get(url, raw=True))
    who = o.get('artistDisplayName') or ''
    rec = {'name': f'raw/{key}.jpg', 'source': f"The Metropolitan Museum of Art {o.get('accessionNumber','')}: {o['title']}", 'page': o.get('objectURL'),
           'license': 'CC0 (Met Open Access)', 'author': who, 'credit': f"画像：{(who + '・') if who else ''}メトロポリタン美術館（CC0）", 'fetched': time.strftime('%Y-%m-%d')}
    open('SOURCES.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n'); print('✓', key, o['title'][:50]); time.sleep(1)
