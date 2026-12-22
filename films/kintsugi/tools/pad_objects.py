#!/usr/bin/env python3
"""Museum object photos (portrait or square) → 16:9 frames: the whole piece in the middle on a blurred, darkened copy of itself,
so the photo layout (which always fills the frame) shows the complete object. Rewrites assets/<key>.jpg and its w/h in assets.json."""
import json
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw
A = json.load(open('assets.json'))
for k, a in A.items():
    if k.startswith('clip:') or a.get('z') is not None or k.split('_')[0] not in ('met', 'cma', 'aic') or any(w in k for w in ('print', 'screen', 'zeshin', '_photo_')): continue
    im = Image.open(a['f']).convert('RGB')
    if im.width / im.height >= 1.6: continue
    H = 1440; im = im.resize((round(im.width * H * .94 / im.height), round(H * .94)), Image.LANCZOS); W = round(H * 16 / 9)
    bg = im.resize((W, round(W * im.height / im.width))).crop((0, 0, W, H)) if W / im.width * im.height >= H else im.resize((round(H * im.width / im.height), H)).crop((0, 0, W, H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(60))).enhance(.55)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rectangle((0, 0, im.width, im.height), fill=255); m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    e = 40; d.rectangle((e, e, im.width - e, im.height - e), fill=255); m = m.filter(ImageFilter.GaussianBlur(e / 2))
    bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2), m); bg.save(a['f'], quality=88)
    a['w'], a['h'] = W, H; print(k, W, H)
json.dump(A, open('assets.json', 'w'), ensure_ascii=False, indent=1)
