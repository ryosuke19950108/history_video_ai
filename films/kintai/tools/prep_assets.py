#!/usr/bin/env python3
"""raw/ GSI stitches → assets/*.jpg + assets.json (zoom and global pixel origin, so the page can place any lat/lon).
Origins are recovered from SOURCES.jsonl (centre lat/lon and its pixel position in the stitch)."""
import json, math, os
from PIL import Image
recs = {json.loads(l)['name']: json.loads(l) for f in ('SOURCES.jsonl', 'SOURCES_clips.jsonl') if os.path.exists(f) for l in open(f, encoding='utf-8') if l.strip()}
meta = {}
for name, r in recs.items():
    key = name.split('/')[-1].rsplit('.', 1)[0]
    photo = not r['source'].startswith('GSI')   # Wikimedia Commons, the Met, the Art Institute of Chicago: pictures without geography
    if photo and not name.endswith('.jpg'):   # a film clip: frames at 30 fps (this film's clip layout); clips.json gives start and length
        import subprocess, glob, shutil
        c = (json.load(open('clips.json')) if os.path.exists('clips.json') else {}).get(key, {}); d = f'assets/clips/{key}'
        shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(c.get('ss', 0)), '-i', name, '-t', str(c.get('dur', 12)), '-vf', 'fps=30,scale=1920:-2', '-q:v', '3', f'{d}/%04d.jpg'], check=True)
        meta['clip:' + key] = {'fps': 30, 'n': len(glob.glob(f'{d}/*.jpg')), 'credit': r['credit'].replace('Public domain', 'パブリックドメイン')}
        continue
    if photo:   # a photograph, not a map: no geography, 1 px = 1 "metre" so span = source pixels across
        im = Image.open(name).convert('RGB'); im.thumbnail((2400, 2400)); im.save(f'assets/{key}.jpg', quality=88)
        bw = key.startswith('st_') or key in ('waves',) and max(abs(a - b) for px in im.resize((64, 64)).getdata() for a, b in ((px[0], px[1]), (px[1], px[2]))) < 24
        meta[key] = {'f': f'assets/{key}.jpg', 'z': None, 'gx0': 0, 'gy0': 0, 'mpp': 1, 'w': im.width, 'h': im.height,
                     'layer': 'photo_bw' if bw else 'seamlessphoto', 'credit': r['credit']}
        continue
    z = int(r['source'].split(' z')[-1]); lat, lon = r['center']; n = 2 ** z
    fx = (lon + 180) / 360 * n * 256
    fy = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n * 256
    im = Image.open(name).convert('RGB')
    if 'USA10' in r['source'] or 'old10' in r['source']: im = im.convert('L').convert('RGB')
    im.save(f'assets/{key}.jpg', quality=88)
    meta[key] = {'f': f'assets/{key}.jpg', 'z': z, 'gx0': round(fx - r['point_px'][0], 2), 'gy0': round(fy - r['point_px'][1], 2),
                 'mpp': r['m_per_px'], 'w': im.width, 'h': im.height, 'layer': r['source'].split(': ')[1].split(' ')[0], 'credit': r['credit']}
import os
for k, v in (json.load(open('assets.json')) if os.path.exists('assets.json') else {}).items():   # entries copied from another film (daisen_z17, mozu_z15) have no record here: keep them
    if k not in meta and os.path.exists(v.get('f', '')): meta[k] = v
json.dump(meta, open('assets.json', 'w'), ensure_ascii=False, indent=1)
print("\n".join(f"{k}: z{v['z']} {v['w']}x{v['h']} {v['layer']}" for k, v in meta.items() if "z" in v))
