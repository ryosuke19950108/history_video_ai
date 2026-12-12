#!/usr/bin/env python3
"""Pages of a Met Open Access photograph album → raw/<key>.jpg, cropped to the photograph on the page (CC0, logged to SOURCES.jsonl).
  python tools/met_album.py <objectID> <key> <page> ...   (page 0 = primary image, n = additionalImages[n-1])"""
import io, json, sys, time, urllib.request
import numpy as np
from PIL import Image
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary)'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read()
oid = sys.argv[1]; o = json.loads(get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}'))
if not o.get('isPublicDomain'): sys.exit('✗ not Open Access')
urls = [o['primaryImage']] + o['additionalImages']
for key, n in zip(sys.argv[2::2], sys.argv[3::2]):
    im = Image.open(io.BytesIO(get(urls[int(n)]))).convert('RGB')
    a = np.asarray(im).astype(int); H, W = a.shape[:2]
    pink = (a[..., 0] - a[..., 1] > 45) & (a[..., 0] > 150)   # the album's pink frame line
    pc = np.where(pink.mean(0) > .25)[0]; pr = np.where(pink.mean(1) > .25)[0]
    x0, x1, y0, y1 = pc.min(), pc.max(), pr.min(), pr.max()
    g = np.asarray(im.convert('L')).astype(float)[y0+20:y1-20, x0+20:x1-20]
    busy = lambda v: np.where(v > 14)[0]   # the cream mat is flat; the photograph is not
    c = busy(g.std(0)); r = busy(g.std(1))
    box = (x0 + 20 + c.min(), y0 + 20 + r.min(), x0 + 20 + c.max(), y0 + 20 + r.max())
    im.crop(box).save(f'raw/{key}.jpg', quality=92)
    who = o.get('artistDisplayName') or ''
    rec = {'name': f'raw/{key}.jpg', 'source': f"The Metropolitan Museum of Art {o.get('accessionNumber','')}: {o['title']} (page {n})", 'page': o.get('objectURL'),
           'license': 'CC0 (Met Open Access)', 'author': who, 'credit': f"写真：{who}・メトロポリタン美術館（CC0）", 'fetched': time.strftime('%Y-%m-%d')}
    open('SOURCES.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n'); print('✓', key, n, box, im.size); time.sleep(.5)
