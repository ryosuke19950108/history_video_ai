#!/usr/bin/env python3
"""映像（動く実写）の割合を測る。build_timeline の後、書き出しの前に必ず実行する。

  python3 tools/footage_share.py films/<name> [--min 40] [--max-still 20]

- 全画面映像   : layout が clip の場面
- 背景映像     : カードや図の後ろに薄く流す映像（bg.clip）。動きはあるが映像としては弱いので別に数える
- 静止画       : layout が photo の場面（写真・版画・図版）
- 静止区間     : 動く映像が画面のどこにもない状態が連続した最長の長さ（秒）

全画面映像が --min ％未満、または静止区間が --max-still 秒を超えると終了コード 1 で止まる。
"""
import json, sys, argparse

ap = argparse.ArgumentParser()
ap.add_argument('film')
ap.add_argument('--min', type=float, default=40.0, help='全画面映像の最低割合（％）')
ap.add_argument('--max-still', type=float, default=20.0, help='映像なしで続いてよい最長秒数')
a = ap.parse_args()

f = json.load(open(f'{a.film}/film.json'))
T = f['dur']; full = bg = photo = 0.0; run = longest = 0.0; at = 0.0; worst = (0, 0)
for s in f['scenes']:
    d = s['t1'] - s['t0']
    moving = s['layout'] == 'clip' or (isinstance(s.get('bg'), dict) and s['bg'].get('clip'))
    if s['layout'] == 'clip': full += d
    elif moving: bg += d
    elif s['layout'] == 'photo': photo += d
    if moving: run = 0.0
    else:
        if run == 0.0: at = s['t0']
        run += d
        if run > longest: longest = run; worst = (at, at + run)

pc = lambda x: x / T * 100
print(f'{a.film}: {T:.0f}s')
print(f'  全画面映像 {pc(full):4.0f}%  ({full:.0f}s)   目標 {a.min:.0f}% 以上')
print(f'  背景映像   {pc(bg):4.0f}%  ({bg:.0f}s)')
print(f'  静止画     {pc(photo):4.0f}%  ({photo:.0f}s)')
print(f'  映像なしの最長区間 {longest:.0f}s（{worst[0]:.0f}–{worst[1]:.0f}s）  上限 {a.max_still:.0f}s')
ok = pc(full) >= a.min and longest <= a.max_still
print('OK' if ok else 'NG: 映像が足りない')
sys.exit(0 if ok else 1)
