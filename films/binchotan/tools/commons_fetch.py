#!/usr/bin/env python3
"""Download Wikimedia Commons files (public domain / CC0 only) for backdrops, logging author, licence and page to SOURCES.jsonl.
  python tools/commons_fetch.py <key> "<File title>" [<key> "<File title>" ...]   → raw/<key>.jpg (width ≤ 1920 px, from the thumbnail server)"""
import json, re, sys, time, urllib.parse, urllib.request
UA = {'User-Agent': 'history-video-ai/0.1 (educational documentary; non-commercial bot)'}
def get(u, raw=False):
    for k in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90) as r: b = r.read()
            return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(30 * (k + 1))
    raise SystemExit('rate limited: ' + u)
a = sys.argv[1:]
for key, title in zip(a[::2], a[1::2]):
    q = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + title, 'prop': 'imageinfo',
            'iiprop': 'url|size|extmetadata', 'iiurlwidth': 1920, 'format': 'json'}))
    ii = next(iter(q['query']['pages'].values()))['imageinfo'][0]; m = ii['extmetadata']
    lic = m.get('LicenseShortName', {}).get('value', '')
    if not re.search(r'public domain|cc0|pd', lic, re.I): sys.exit(f'✗ {title}: licence {lic} (only public domain / CC0 are fetched)')
    video = re.search(r'\.(webm|ogv|ogg|mpg|mpeg)$', title, re.I)
    url = ii['url'] if video else (ii.get('thumburl') or ii['url'])
    if video:   # this film: a transcoded WebM (≤1080p) from the derivatives list; the original-file server rate-limits hard
        vq = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + title, 'prop': 'videoinfo', 'viprop': 'derivatives', 'format': 'json'}))
        der = [d['src'] for d in next(iter(vq['query']['pages'].values()))['videoinfo'][0].get('derivatives', [])]
        pick = [u for q in ('1080p.vp9.webm', '720p.vp9.webm', '1080p.webm', '720p.webm') for u in der if u.endswith(q)]
        if pick: url = pick[0]; video = re.search(r'\.(webm)$', url)   # stills: the thumbnail server (≤1920 px); the original-file server rate-limits hard
    ext = video.group(1).lower() if video else 'jpg'
    data = get(url, raw=True)
    if video:   # big film files live on tmpfs; raw/ keeps a symlink (this film: the disk is nearly full)
        import os; tgt = f'/home/user/binchotan_work/tmp/{key}.{ext}'; open(tgt, 'wb').write(data)
        if os.path.lexists(f'raw/{key}.{ext}'): os.remove(f'raw/{key}.{ext}')
        os.symlink(tgt, f'raw/{key}.{ext}')
    else: open(f'raw/{key}.{ext}', 'wb').write(data)
    art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()
    rec = {'name': f'raw/{key}.{ext}', 'source': 'Wikimedia Commons: ' + title, 'page': ii['descriptionurl'], 'license': lic, 'author': art,
           'credit': f'{"映像" if video else "写真"}：{art}（{lic}／Wikimedia Commons）', 'fetched': time.strftime('%Y-%m-%d')}
    open('SOURCES.jsonl', 'a', encoding='utf-8').write(json.dumps(rec, ensure_ascii=False) + '\n'); print('✓', key, lic, art[:40]); time.sleep(20)
