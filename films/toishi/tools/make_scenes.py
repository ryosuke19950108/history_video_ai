#!/usr/bin/env python3
"""Scene assignment for 京都の天然砥石の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; 層を見つける。…研ぐ。 and もう少し待て。… are joined by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (toishi is this film's addition: three grades of stone, a magnified edge, a laminated blade, the seafloor, radiolaria,
rock strata, a plate carrying the mud to a continent, quartz grains, a blade on a wet stone, a whetstone from above — all schematics without figures;
aizome (chain) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art and the Art Institute of Chicago (a whetstone surimono, Hokkei's kitchen knife,
Masanobu's Shoki sharpening a sword, Hokusai's sawyers, Kyoto prints by Hiroshige and Hokusai, Kaikei's wooden Buddhist sculptures, ancient whetstones,
Stillfried & Co.'s 1870s photographs). No public-domain photograph of Kyoto whetstone mining was found, so mining and sharpening are drawn.
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

KYOTO = [35.011, 135.768]; KAMEOKA = [35.013, 135.573]; NARUTAKI = [35.03, 135.69]; SHIGA = [35.25, 136.05]; KAGAWA = [34.25, 133.95]
GSI_KEYS = ('kameoka', 'kyotonw', 'nwmount')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kitagawa Utamaro': '喜多川歌麿', 'Utagawa Hiroshige': '歌川広重', 'Okumura Masanobu': '奥村政信', 'Totoya Hokkei': '魚屋北渓',
      'Kaikei': '快慶', 'Genki (Komai Ki)': '駒井源琦', 'Raimund von Stillfried': 'シュティルフリート'}
PHOTO = {}
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if not r['source'].startswith('GSI'):
        c = r['credit']
        for en, ja in JA.items(): c = c.replace(en, ja)
        c = re.sub(r'(Unknown|Unidentified)[^・]*・', '', c)
        PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c

A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'
JAPAN = {'c': [35.6, 135.0], 'w': 17}; KINKI = {'c': [35.0, 135.6], 'w': 3.4}; WJ = {'c': [34.7, 134.6], 'w': 5}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), **kw}
def FULL(k): return min(A[k]['w'] * .98, A[k]['h'] * 16 / 9 * .98) if k in A and A[k]['z'] is None else 1500
def PF(img, z0=1.0, z1=.86, **kw): f = FULL(img); return P(img, None, (int(f * z0), int(f * z1)), **kw)
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def ROWS(kicker, rows, bg=None, **kw): return {'layout': 'rows', 'kicker': kicker, 'rows': [r if isinstance(r, dict) else {'k': r[0], 'v': r[1] if len(r) > 1 else '', 'hi': len(r) > 2} for r in rows], 'bg': bg, **kw}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'year', 'bg': kw.pop('bg', None), **kw}
def B(img, at=None, span=1500, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def AZ(mode, kicker=None, **kw): return {'layout': 'aizome', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def TS(mode, kicker=None, **kw): return {'layout': 'toishi', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name): return CARD('だが、', 'この説にも弱点がある。', kicker=f'説 {n} · {name}')


LX = 1360   # label column right of the drawings
def grades(hi=None, labels=(), **kw): return TS('grades', '砥石の3つの種類', hi=hi, labels=list(labels), **kw)
def edge(polish=0, labels=(), **kw): return TS('edge', '研いだ刃先（模式図）', polish=polish, labels=list(labels), **kw)
def blade(stone=None, labels=(), **kw): return TS('blade', '日本の刃物の断面（模式図）', stone=stone, labels=list(labels), **kw)
def sea(labels=(), **kw): return TS('sea', '2億5000万年前の海（模式図）', labels=list(labels), **kw)
def rad(labels=(), **kw): return TS('rad', '放散虫（模式図）', labels=list(labels), **kw)
def strata(labels=(), k='石の層（模式図）', **kw): return TS('strata', k, labels=list(labels), **kw)
def plate(labels=(), **kw): return TS('plate', '海の底の移動（模式図）', labels=list(labels), **kw)
def grains(labels=(), **kw): return TS('grains', '砥石の表面（拡大の模式図）', labels=list(labels), **kw)
def stroke(labels=(), **kw): return TS('stroke', '水で研ぐ（模式図）', labels=list(labels), **kw)
def stone(labels=(), k='天然の砥石（模式図）', **kw): return TS('stone', k, labels=list(labels), **kw)
GR3 = [{'label': '荒砥', 'col': '#8A7F70'}, {'label': '中砥', 'col': '#B3A58C'}, {'label': '仕上げ砥', 'col': '#D8CFB8'}]
def gr3(hi=None, **kw): return AZ('chain', '荒い石から細かい石へ', steps=GR3, hi=hi, dt=.3, **kw)
MINE = [{'label': '層を\n見つける', 'col': '#D9C98E'}, {'label': '割り\n取る', 'col': '#8C7A5A'}, {'label': '筋を\n除く', 'col': '#C0504D'}, {'label': '面を\n整える', 'col': '#D8CFB8'}, {'label': '水と力で\n研ぐ', 'col': '#8FE0E2'}]
def mine(hi=None, **kw): return AZ('chain', '山から台所まで（主な手順）', steps=MINE, hi=hi, dt=.22, **kw)
EARTH = [{'label': '海が\n粒をそろえる', 'col': '#6E9AB0'}, {'label': '大地が\n押し固める', 'col': '#8C7A5A'}, {'label': '雨が\n緩める', 'col': '#8FE0E2'}]
def earth(hi=None, **kw): return AZ('chain', '石の加減（説2）', steps=EARTH, hi=hi, dt=.3, **kw)
FLOW = [{'label': '深い海', 'col': '#6E9AB0'}, {'label': '大地', 'col': '#8C7A5A'}, {'label': '人の目と手', 'col': '#C8A24E'}, {'label': '光る刃', 'col': '#E6EAEE'}]
def flow(hi=None, **kw): return AZ('chain', '1本の線として見ると', steps=FLOW, hi=hi, dt=.3, **kw)
TOOLS = [{'label': '宮大工の\nかんな', 'col': '#C8A24E'}, {'label': '料理人の\n包丁', 'col': '#E6EAEE'}, {'label': '仏師の\nのみ', 'col': '#8C7A5A'}]
TH4 = [{'k': '説 1', 'name': '深い海の\n粒'}, {'k': '説 2', 'name': '大地の\n加減'}, {'k': '説 3', 'name': '砕ける\n粒'}, {'k': '説 4', 'name': '都の\n目利き'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
HARD = [('海の底の泥', 'そのままでは軟らかすぎる'), ('京都の石', '粒が少しずつはがれる固さ'), ('硯に使われるような石', '緻密で研げない')]
def hard(i, **kw): return ROWS('ちょうどよい硬さ', [(a, b, 1) if j == i else (a, b) for j, (a, b) in enumerate(HARD)], **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E750 = ev(750, '正倉院文書に砥石の名', '奈良時代', 1); E1890 = ev(1890, '人造の砥石', '19世紀の終わりごろ', 1); E2020 = ev(2020, '合砥の採掘は1か所に', '2020年の記事', -1)
SHOWA = {'from': 1965, 'to': 1975, 'label': '昭和40年代 · 工場が減り始める', 'hi': True}
def otl(evs, **kw): return TL('砥石の記録', [600, 2050], 200, list(evs), **kw)
def mtl(evs, sp=True, **kw): return TL('砥石のいま', [1860, 2030], 20, list(evs), spans=[SHOWA] if sp else [], **kw)
OVERSEA = [('コティキュール', 'ベルギー · 黄色い石 · ローマの時代から'), ('アーカンソーの石', 'アメリカ · 油をつけて研ぐ')]
def oversea(i, **kw): return ROWS('海外の名高い砥石', [(a, b, 1) if j == i else (a, b) for j, (a, b) in enumerate(OVERSEA)], **kw)
NM = 24000   # nwmount / kyotonw span (m, z13)
BG_NW = B('nwmount', None, 22000, .38); BG_KA = B('kameoka', None, 3000, .38)
ST_WR = '砥石と剃刀（摺物）· 1811年'; ST_KNIFE = '北渓 · 花瓶と包丁（摺物）· 1816年'; ST_KITCHEN = '歌麿 · 台所 · 1795年'
ST_FUDO = '快慶 · 不動明王（木造）· 13世紀初め'; ST_JIZO = '快慶 · 地蔵菩薩（木造）· 1202年ごろ'; ST_ARASHI = '広重 · 京都名所 嵐山満花 · 1834年ごろ'
ST_TOGETSU = '北斎 · 山城嵐山吐月橋 · 1830年ごろ'; ST_SEASONS = '駒井源琦 · 京都四季図 · 1778年'; ST_STREET = '広重 · 京の町 · 1840年ごろ'
ST_SANJO = '広重 · 京 三条大橋 · 1847〜52年'; ST_EG = '古代エジプトの砥石 · 前16〜前14世紀ごろ'; ST_SHOKI = '政信 · 剣を研ぐ鍾馗 · 1725年ごろ'
ST_TOTOMI = '北斎 · 遠江山中（木を挽く職人）· 1830年代'; ST_KINKAKU = '広重 · 京都名所 金閣寺 · 1834年ごろ'; ST_YASE = '広重 · 京都名所 八瀬之里 · 1834年ごろ'
ST_ALBUM = '1870年代の写真'

S = [
 # はじめに (1-19)
 PF('whetrazor', 1.0, .78, stamp=ST_WR, text=T('京都の山の石は', 'なぜ刃を鋭くするのか')),
 PF('egwhet', 1.0, .8, stamp=ST_EG, text=T('刃物を研ぐ石なら', '世界のどこにでもある')),
 edge(.35, [LB('こすれば', LX, 400), LB('刃はつくかもしれない', LX, 470, hi=1)]),
 PF('knife', 1.0, .8, stamp=ST_KNIFE, text=T('透けるかんなくず、', '角の立つ刺身')),
 MAP(JAPAN, places=[PL(KYOTO, '京都', 1, col='gold')], note='最後の仕上げに使える石は、限られた土地からしか出なかった'),
 P('nwmount', None, (NM, 17000), text=T('京都の北西', '連なる山々')),
 stone([LB('合砥', LX - 160, 840, hi=1, s=56), LB('仕上げに使う天然の砥石', LX - 160, 900, s=30)]),
 grades(2),
 CARD('不思議なのは、', 'その石が生まれた場所。'),
 sea(rad=1, labels=[LB('もとは', LX - 60, 330), LB('深い海の底の泥', LX - 60, 400, hi=1)]),
 CARD('今からおよそ', '2億5000万年前。', gold=1),
 PF('kitchen', 1.0, .82, stamp=ST_KITCHEN, text=T('太古の泥が', '台所の包丁を研いでいた')),
 plate(fold=1),
 edge(1, anim=1, **{'from': .2}),
 PF('totomi', 1.0, .85, stamp=ST_TOTOMI, text=T('今も', 'この石を手放さない職人')),
 PF('shoki', 1.0, .6, stamp=ST_SHOKI, text=T('京都の砥石が秘めた', '刃を光らせる力の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 3つの顔を持つ石 (20-52)
 CH('01', '3つの顔を持つ石', '砥石とは何か', B('whetrazor', None, 3000, .4)),
 grades(),
 grades(),
 grades(0, [LB('欠けた刃の形を整える', 260, 860, s=34)]),
 grades(1, [LB('傷をならし、切れる刃をつける', 260, 860, s=34)]),
 grades(2, [LB('細かな傷を消し、刃先を滑らかに', 260, 860, s=34)]),
 gr3(),
 CARD('なぜ、', 'そこまで手間をかけるのか。'),
 edge(.5, [LB('刃先を', LX, 400), LB('顕微鏡でのぞく', LX, 470, hi=1)]),
 PF('fudo', 1.0, .6, stamp=ST_FUDO, text=T('仏像を彫る研究者', '刃先を200倍ほどに拡大')),
 edge(.3, [LB('滑らかに見えた刃にも', LX, 400), LB('細かい傷がたくさん', LX, 470, hi=1)]),
 edge(.3, chip=1, labels=[LB('刃はその傷から', LX, 400), LB('欠けていく', LX, 470, hi=1)]),
 edge(1, anim=1, labels=[LB('どれだけ傷を少なく', LX, 400), LB('研げるか', LX, 470, hi=1)], **{'from': .3}),
 PF('knife', 1.0, .7, stamp=ST_KNIFE, text=T('日本の刃物の', 'もう1つの事情')),
 blade(labels=[LB('2種類の鉄を', LX, 400), LB('張り合わせる', LX, 470, hi=1)]),
 blade(labels=[LB('刃先には硬い鋼', LX, 400, hi=1), LB('支える側に軟らかい鉄', LX, 470)]),
 blade(labels=[LB('硬い鋼', LX, 400, hi=1), LB('よく切れるが折れやすい', LX, 470, s=34)]),
 blade(labels=[LB('軟らかい鉄', LX, 400, hi=1), LB('切れないが粘り強い', LX, 470, s=34)]),
 blade(labels=[LB('両方の良さを', LX, 400), LB('1本にまとめる', LX, 470, hi=1)]),
 CARD('ところが、', '研ぐときには厄介になる。'),
 blade('hard', [LB('石が硬すぎると', LX, 400), LB('軟らかい鉄が傷つく', LX, 470, hi=1)]),
 blade('soft', [LB('軟らかすぎれば', LX, 400), LB('硬い鋼が研げない', LX, 470, hi=1)]),
 blade('just', [LB('両方を同時に整える', LX, 400), LB('ちょうどよい石', LX, 470, hi=1)]),
 P('kyotonw', None, (NM, 18000), text=T('その難しい注文に応えた', '京都の合砥')),
 PF('egwhet', .9, .75, stamp=ST_EG, text=T('海外にも', '名高い砥石はある')),
 oversea(0),
 oversea(1),
 oversea(1, note='仏像彫刻の研究者も試している'),
 CARD('よく削れるが、', '日本の刃物には当たりが少し違う。'),
 CARD('石の良し悪しではない。'),
 blade(labels=[LB('刃物の作り方が違えば', LX, 400), LB('合う石も違う', LX, 470, hi=1)]),
 PF('shoki', 1.0, .55, stamp=ST_SHOKI, text=T('どの土地にも', 'その土地の刃物に合う石')),
 PF('whetrazor', .9, .75, stamp=ST_WR, text=T('砥石を見れば', '暮らした人々の刃物がわかる')),
 # 02 2億5000万年の泥 (53-82)
 CH('02', '2億5000万年の泥', '京都の砥石の生まれ', BG_NW),
 CARD('話は', '2億5000万年ほど前へ。', gold=1),
 sea(labels=[LB('陸から遠く離れた', LX - 60, 330), LB('深い海の底', LX - 60, 400, hi=1)]),
 sea(sieve=1, labels=[LB('川の砂も届かない', LX - 60, 330), LB('静かな世界', LX - 60, 400, hi=1)]),
 sea(rad=1, labels=[LB('降ってくるのは', LX - 60, 330), LB('細かなちりと小さな殻', LX - 60, 400, hi=1)]),
 rad([LB('放散虫', LX, 420, hi=1, s=56)]),
 rad([LB('目に見えないほど', LX, 400), LB('小さな生き物', LX, 470, hi=1)]),
 rad([LB('殻は', LX, 400), LB('ガラスに近い成分', LX, 470, hi=1)]),
 sea(rad=1, pile=1, labels=[LB('雪のように沈み', LX - 60, 330), LB('海の底に積もる', LX - 60, 400, hi=1)]),
 sea(rad=1, pile=1, labels=[LB('積もる速さは', LX - 60, 330), LB('気が遠くなるほど遅い', LX - 60, 400, hi=1)]),
 CARD('1000年で', 'およそ1ミリ。', kicker='積もる速さ（紹介されている一例）', gold=1),
 strata(slab=1, labels=[LB('3万年分の', LX + 20, 640), LB('海の時間', LX + 20, 700, hi=1)]),
 strata(slab=1, labels=[LB('人が列島で暮らした時間の大半が', 260, 900, s=34)]),
 CARD('生き物の世界が', '大きく入れ替わろうとしていた。'),
 CARD('多くの生き物が姿を消し、', '新しい時代が始まる境目。'),
 strata(seam=1, seamlab='境目の近く'),
 strata(seam=1, seamlab='地球の歴史の曲がり角'),
 plate(),
 plate(),
 plate(fold=1),
 P('nwmount', None, (NM, 16000), text=T('京都の山で', '海の石が採れる理由')),
 ROWS('京都府の資料', [('鳴滝砥石', '三畳紀という古い時代の岩', 1)], bg=BG_NW),
 stone([LB('コノドントの化石が', LX - 160, 840), LB('見えることもある', LX - 160, 900, hi=1)], col='#C9C4B0'),
 stone([LB('大きさは', LX - 160, 840), LB('1ミリもない', LX - 160, 900, hi=1)], col='#C9C4B0'),
 stone([LB('太古の海の生き物が', LX - 160, 840), LB('石の中に眠る', LX - 160, 900, hi=1)], col='#C9C4B0', wet=1),
 PF('egwhet', .8, .7, stamp=ST_EG, text=T('人が石を使ってきた', '長い歴史')),
 CARD('縄文時代の遺跡から、', '砂岩の砥石。'),
 otl([hi_(E750)], note='亀岡市の天然砥石館の説明による'),
 otl([hi_(E750)], note='そこにはすでに「青砥」という言葉があった'),
 CARD('京都の石がいつから知られたのか、', 'はっきりした年はわかっていない。'),
 # 03 山から台所まで (83-129)
 CH('03', '山から台所まで', '1丁の砥石ができるまで', BG_KA),
 strata(labels=[LB('まず', LX + 20, 400), LB('石の層を探し当てる', LX + 20, 470, hi=1)]),
 strata(seam=1, seamlab='わずかに挟まる層'),
 strata(labels=[LB('層ごとに', LX + 20, 400), LB('硬さも色も違う', LX + 20, 470, hi=1)]),
 strata(seam=1, seamlab='灯りを頼りに岩の肌を読む'),
 strata(seam=1, seamlab='どこに楔を入れるか'),
 CARD('間違えれば、', '2億年を越えてきた石が砂利に。'),
 P('kameoka', KAMEOKA, (3200, 2400), text=T('京都府 亀岡市', '幅30メートル、高さ10メートル')),
 CARD('1人で、', 'およそ30年。', kicker='亀岡の採掘（番組での紹介）', gold=1),
 P('kameoka', KAMEOKA, (2400, 2000), text=T('層を見きわめながら', '手で少しずつ')),
 P('kameoka', KAMEOKA, (2000, 1700), text=T('急がないことが', 'よい砥石を得る近道')),
 mine(),
 stone(suji=1, labels=[LB('筋を見きわめて', LX - 160, 860), LB('切り分ける', LX - 160, 920, hi=1)]),
 stone(suji=1),
 stone(suji=1, labels=[LB('硬い筋が残ると', LX - 160, 860), LB('刃に傷がつく', LX - 160, 920, hi=1)]),
 stone(wet=1, labels=[LB('水で濡らし', LX - 160, 860), LB('色の変わり方で筋を探す', LX - 160, 920, hi=1)]),
 stone(labels=[LB('面を平らに整え', LX - 160, 860), LB('ようやく1丁の砥石に', LX - 160, 920, hi=1)]),
 stone(seed=31, col='#CFC6A6', labels=[LB('同じ層から出ても', LX - 160, 860), LB('2つとして同じものはない', LX - 160, 920, hi=1)]),
 PF('whetrazor', .8, .7, stamp=ST_WR, text=T('使ってみて初めて', 'その石の性格がわかる')),
 stroke(labels=[LB('研ぐ側にも', LX - 100, 330), LB('技がいる', LX - 100, 400, hi=1)]),
 stroke(drops=1, labels=[LB('石を水で濡らし', LX - 100, 330), LB('刃をぴたりと当てる', LX - 100, 400, hi=1)]),
 stroke(drops=1, labels=[LB('海外には油の砥石も', LX - 100, 330), LB('日本の砥石は水で研ぐ', LX - 100, 400, hi=1)]),
 PF('togetsu', 1.0, .8, stamp=ST_TOGETSU, text=T('きれいな水が', '身近にあった')),
 edge(.5, [LB('力を入れすぎれば丸く', LX, 400), LB('角度がぶれれば傷', LX, 470, hi=1)]),
 stroke(slurry=1, labels=[LB('とろりとした', LX - 100, 330), LB('泥のような汁', LX - 100, 400, hi=1)]),
 stroke(slurry=1, labels=[LB('砥汁', LX - 100, 360, hi=1, s=56)]),
 stone(slurry=1, labels=[LB('慣れた人ほど', LX - 160, 860), LB('洗い流さずに使う', LX - 160, 920, hi=1)]),
 PF('jizo', 1.0, .55, stamp=ST_JIZO, text=T('1体に取りかかる前に', '40本ほどの刃物を研ぐ')),
 PF('fudo', .9, .55, stamp=ST_FUDO, text=T('彫っている間も', '切れ味が落ちれば研ぎ直す')),
 PF('fudo', .8, .5, stamp=ST_FUDO, text=T('木に向かう時間の陰に', '石に向かう時間')),
 PF('jizo', .8, .5, stamp=ST_JIZO, text=T('仕上がった仏像から', 'その時間は見えない')),
 mine(hi=[0, 1, 2, 3, 4]),
 mine(hi=[0, 1, 2, 3, 4], note='どれか1つが欠けても、鋭い刃は生まれない'),
 CARD('地の底の石と人の指先は、', 'どうやって出会ったのだろうか。'),
 CARD('現代の研究は、', '砥石の中身にも光を当ててきた。'),
 ROWS('京都府の資料', [('砥石になる岩', '珪質頁岩', 1), ('掘られた部分', '風化して淡い黄色や青灰色になったところ')], bg=BG_NW),
 grains(labels=[LB('珪質', 1300, 360, hi=1, s=48), LB('石英と同じ成分を多く含む', 1300, 430, s=32)]),
 grains(labels=[LB('石英は硬い鉱物', 1300, 360, hi=1), LB('ガラスにも傷をつける', 1300, 430, s=32)]),
 grains(labels=[LB('細かな石英の粒が', 1300, 360), LB('鋼を削る小さな刃に', 1300, 430, hi=1)]),
 P('kameoka', KAMEOKA, (2600, 2000), text=T('昔の人の目の', '確かさ')),
 strata(seam=1, seamlab='砥石になるわずかな層'),
 strata(seam=1, seamlab='隣の岩は硬すぎる'),
 stone(wet=1, labels=[LB('色と手触りだけで', LX - 160, 860), LB('境目を読み分ける', LX - 160, 920, hi=1)]),
 MAP(JAPAN, places=[PL(KYOTO, '京都', 1, col='gold')], note='粒が細かく硬い岩は、ほかの土地にもある'),
 MAP(KINKI, places=[PL(NARUTAKI, '京都の北部', -1, col='gold'), PL(SHIGA, '滋賀の一部', 1, col='gold')], note='これほどの仕上げ砥が出るのは、この一帯の地層だけではないか（研究者の見方）'),
 CARD('いったい', '何が違うのか。'),
 th4(),
 # 04 深い海の細かな粒 (130-150)
 CH('04', '深い海の細かな粒', '説 1', BG_NW),
 sea(sieve=1, labels=[LB('陸に近い海には', LX - 60, 330), LB('砂や小石が混じる', LX - 60, 400, hi=1)]),
 edge(.25, chip=1, labels=[LB('大きな粒が1つでも', LX, 400), LB('刃に深い傷', LX, 470, hi=1)]),
 sea(sieve=1, rad=1, labels=[LB('遠い海の底に届くのは', LX - 60, 330), LB('軽いちりだけ', LX - 60, 400, hi=1)]),
 sea(sieve=1, labels=[LB('粗い粒は途中で沈み', LX - 60, 330), LB('細かなものだけが残る', LX - 60, 400, hi=1)]),
 sea(sieve=1, pile=1, labels=[LB('広い海そのものが', LX - 60, 330), LB('巨大なふるい', LX - 60, 400, hi=1)]),
 grains(labels=[LB('天然砥石館の館長', 1300, 360), LB('京都の石は粒が細かい', 1300, 430, hi=1)]),
 edge(.8, [LB('刃先は', LX, 400), LB('指で触れてもわからない薄さ', LX, 470, hi=1, s=34)]),
 edge(.4, chip=1, labels=[LB('粗い粒が当たれば', LX, 400), LB('目に見えない欠け', LX, 470, hi=1)]),
 grains(labels=[LB('粒がそろうから', 1300, 360), LB('刃の全体に同じ力', 1300, 430, hi=1)]),
 edge(1, anim=1, labels=[LB('深い傷を作らず', LX, 400), LB('少しずつ滑らかに', LX, 470, hi=1)], **{'from': .5}),
 PF('totomi', .9, .8, stamp=ST_TOTOMI, text=T('情景を', '思い浮かべてみたい')),
 stroke(drops=1, labels=[LB('明け方の仕事場', LX - 100, 330), LB('かんなの刃を当てる', LX - 100, 400, hi=1)]),
 stroke(sound=1, labels=[LB('しゃり、という音が', LX - 100, 330), LB('だんだん低く', LX - 100, 400, hi=1)]),
 stroke(sound='fade', labels=[LB('音が消えたら', LX - 100, 330), LB('仕上がり', LX - 100, 400, hi=1)]),
 PF('st_men', .95, .8, stamp=ST_ALBUM, text=T('弟子は', '音に耳を澄ませる')),
 stroke(labels=[LB('傷をつける粒がない', LX - 100, 330), LB('石は黙って刃を滑らせる', LX - 100, 400, hi=1)]),
 WEAK(1, '深い海の細かな粒'),
 MAP(JAPAN, note='深い海で積もった岩は、日本の各地で見つかっている'),
 CARD('世界を見渡せば、', 'さらに多いはずだ。'),
 th4(hi=[0], note='なぜ京都なのかを説明するには足りない'),
 # 05 大地が加減した硬さ (151-176)
 CH('05', '大地が加減した硬さ', '説 2', BG_NW),
 plate(fold=1, labels=[LB('大地の力が', 260, 330), LB('ちょうどよい硬さに仕上げた', 260, 400, hi=1)]),
 hard(0),
 hard(2),
 hard(2, note='刃が滑るばかりで、なかなか研げない'),
 hard(1),
 strata(labels=[LB('地表に近づいてからの', LX + 20, 400), LB('風化も大切', LX + 20, 470, hi=1)]),
 ROWS('京都府の資料', [('砥石として掘られたのは', '岩が風化した部分', 1)], bg=BG_NW),
 strata(labels=[LB('雨水がしみ込み', LX + 20, 400), LB('石をわずかに緩める', LX + 20, 470, hi=1)]),
 earth(),
 earth(hi=[0, 1, 2], note='その加減が、偶然にもぴたりと合った'),
 strata(seam=1, seamlab='薄く限られた層'),
 strata(seam=1, seamlab='隣の岩は別の硬さ'),
 P('nwmount', None, (NM, 15000), text=T('条件のそろった場所は', 'ほんのわずか')),
 strata(seam=1, seamlab='暗い坑道で細い層を追う'),
 CARD('坑道の奥を', '想像してみよう。'),
 strata(tap=1, k='岩の肌を叩く（模式図）'),
 strata(tap=1, k='岩の肌を叩く（模式図）'),
 strata(tap=1, k='岩の肌を叩く（模式図）'),
 strata(seam=1, tap=1, k='岩の肌を叩く（模式図）', seamlab='その間のわずかな厚み'),
 strata(seam=1, k='岩の肌を叩く（模式図）', seamlab='ここだ'),
 stone(labels=[LB('音と手触りで', LX - 160, 860), LB('硬さを見つけ出す', LX - 160, 920, hi=1)]),
 WEAK(2, '大地が加減した硬さ'),
 CARD('どのくらいの圧力と風化で最上になるのか、', 'はっきりした数字は示されていない。'),
 MAP(KINKI, places=[PL(NARUTAKI, '京都の北部', -1, col='gold'), PL(SHIGA, '滋賀', 1)], note='似た道をたどった岩の層は、近くの地域にも続いている'),
 th4(hi=[1], note='結果から振り返った話にも聞こえてしまう'),
 # 06 砕けて育つ粒 (177-202)
 CH('06', '砕けて育つ粒', '説 3', B('whetrazor', None, 3000, .4)),
 grains(crush=1, labels=[LB('粒が砕けながら', 1300, 360), LB('さらに細かくなる', 1300, 430, hi=1)]),
 blade(labels=[LB('硬い鋼と', LX, 400), LB('軟らかい鉄の刃', LX, 470, hi=1)]),
 blade('hard', [LB('同じ粒が同じ強さで', LX, 400), LB('軟らかい鉄に傷', LX, 470, hi=1)]),
 blade('just', [LB('粒がやさしくなれば', LX, 400), LB('両方を整えられる', LX, 470, hi=1)]),
 grains(synth=1, labels=[LB('人が作る砥石', 1300, 360, hi=1), LB('硬い粒', 1300, 430)]),
 grains(synth=1, labels=[LB('粒の大きさがそろい', 1300, 360), LB('働きが読みやすい', 1300, 430, hi=1)]),
 grains(crush=1, labels=[LB('京都の石の粒は', 1300, 360), LB('研ぐうちに砕けていく', 1300, 430, hi=1)]),
 grains(crush=1, slurry=1, labels=[LB('初めは粗く、潰れて細かく', 1300, 360, s=34), LB('最後はやさしく刃をなでる', 1300, 430, hi=1, s=34)]),
 grains(crush=1, slurry=1, labels=[LB('研ぎながら', 1300, 360), LB('別の石に変わっていく', 1300, 430, hi=1)]),
 stone(slurry=1, labels=[LB('慣れた人が', LX - 160, 860), LB('砥汁を流さない理由', LX - 160, 920, hi=1)]),
 grains(crush=1, slurry=1, labels=[LB('汁の中に', 1300, 360), LB('砕けて細かくなった粒', 1300, 430, hi=1)]),
 stone(slurry=1, labels=[LB('それこそが', LX - 160, 860), LB('仕上げの主役', LX - 160, 920, hi=1)]),
 stroke(slurry=1, labels=[LB('角で軽くこすり', LX - 100, 330), LB('わざと汁を出す', LX - 100, 400, hi=1)]),
 PF('kitchen', .9, .75, stamp=ST_KITCHEN, text=T('情景を', '思い浮かべてみたい')),
 stroke(slurry=1, labels=[LB('店じまいの後', LX - 100, 330), LB('板前が1人で包丁を研ぐ', LX - 100, 400, hi=1)]),
 stroke(slurry=1, labels=[LB('灰色の汁が', LX - 100, 330), LB('刃を包む', LX - 100, 400, hi=1)]),
 PF('kitchen', .8, .7, stamp=ST_KITCHEN, text=T('水を足そうとした手を', '首を振って止める')),
 stone(slurry=1, labels=[LB('もう少し待て。', LX - 160, 860), LB('この汁が仕事をしてくれる', LX - 160, 920, hi=1)]),
 edge(1, anim=1, labels=[LB('曇りのない細い線が', LX, 400), LB('1本、まっすぐに', LX, 470, hi=1)], **{'from': .6}),
 WEAK(3, '砕けて育つ粒'),
 grains(crush=1, labels=[LB('粒がどう砕け', 1300, 360), LB('刃先をどう変えるのか', 1300, 430, hi=1)]),
 CARD('細かく確かめた報告は、', '今回調べた範囲では見つけられなかった。'),
 CARD('職人の手応えとしては語られても、', '石ごとの違いが大きい。'),
 stone(seed=5, col='#C8BFA0', labels=[LB('同じ山の石でも', LX - 160, 860), LB('よく働くものとそうでないもの', LX - 160, 920, hi=1, s=34)]),
 th4(hi=[2], note='誰もが同じ結果を得られるとは限らない'),
 # 07 目利きが育てた名石 (203-229)
 CH('07', '目利きが育てた名石', '説 4', B('kyoseasons', None, 3900, .4)),
 PF('kyoseasons', 1.0, .6, stamp=ST_SEASONS, text=T('京都だったからこそ', 'よい石が見いだされた')),
 PF('sanjo', 1.0, .8, stamp=ST_SANJO, text=T('京都には', '長く都が置かれていた')),
 PF('kinkaku', 1.0, .82, stamp=ST_KINKAKU, text=T('寺や神社を建てる大工', '仏像を彫る仏師')),
 PF('kyostreet', 1.0, .82, stamp=ST_STREET, text=T('料理人も', '細工の職人も集まる町')),
 PF('kyostreet', .85, .72, stamp=ST_STREET, text=T('刃物を使う人が多く', '注文の厳しい町')),
 CARD('最上の仕事を求められる職人は、', '最上の砥石を求める。'),
 P('nwmount', None, (NM, 16000), text=T('山の人々が', '石を選び抜いていった')),
 ROWS('石の呼び名（一例）', [('中山', '山の名'), ('大突', ''), ('奥殿', '山の名'), ('菖蒲', '')]),
 ROWS('石の呼び名（一例）', [('中山', '山の名', 1), ('大突', '', 1), ('奥殿', '山の名', 1), ('菖蒲', '', 1)]),
 ROWS('名前のつけ方', [('掘られた山の名', '中山・奥殿など'), ('層の名', ''), ('色や模様の名', '')]),
 CARD('細かく分ければ、', '30種類にもなるという。', gold=1),
 PF('whetrazor', .85, .7, stamp=ST_WR, text=T('違いのわかる', '使い手がいた')),
 PF('st_shop', 1.0, .85, stamp=ST_ALBUM, text=T('情景を', '砥石を売る店先')),
 stone(labels=[LB('並んだ石を', LX - 160, 860), LB('端から順に手に取る', LX - 160, 920, hi=1)]),
 stone(wet=1, labels=[LB('水をひとしずく', LX - 160, 860), LB('乾いていく速さを見る', LX - 160, 920, hi=1)]),
 stroke(labels=[LB('のみの刃をそっと当て', LX - 100, 330), LB('また首をかしげる', LX - 100, 400, hi=1)]),
 PF('st_shop', .85, .75, stamp=ST_ALBUM, text=T('店の主人は', '急かさない')),
 PF('st_shop', .75, .68, stamp=ST_ALBUM, text=T('半日かけて1丁を選ぶ客こそ', 'よい客')),
 WEAK(4, '目利きが育てた名石'),
 CARD('いくら目利きがいても、', 'よい石がなければ始まらない。'),
 MAP(WJ, places=[PL(KYOTO, '京都', 1, col='gold'), PL(KAGAWA, '香川県の中世の遺跡', -1)], note='京都から運ばれた可能性が高いとされる砥石が多く見つかった（報告）'),
 MAP(WJ, places=[PL(KYOTO, '京都', 1, col='gold'), PL(KAGAWA, '香川県の中世の遺跡', -1)], routes=[RT(KYOTO, KAGAWA, None, col='gold', dashed=1, t=.3, wd=3)]),
 MAP(WJ, places=[PL(KYOTO, '京都', 1, col='gold'), PL(KAGAWA, '香川県の中世の遺跡', -1)], routes=[RT(KYOTO, KAGAWA, '重い石を遠くまで', col='gold', dashed=1, t=.1, wd=3)]),
 CARD('都の職人にいつ広まったのか、', '記録はまだ十分にそろっていない。'),
 CARD('人が石を育てたのか、', '石が人を育てたのか。'),
 th4(hi=[3], note='その順番は見えてこない'),
 # 08 決着はついていない (230-246)
 CH('08', '決着はついていない', '4つの説', BG_NW),
 th4(hi=[0]),
 th4(hi=[1]),
 th4(hi=[2]),
 th4(hi=[3]),
 th4(hi=[0, 1, 2, 3], note='おそらく、どれか1つではない'),
 flow(),
 flow(hi=[2], note='2億5000万年の最後のほんの一瞬に、人の手が加わった'),
 P('nwmount', None, (NM, 18000), text=T('石だけがあっても', 'ただの山の岩')),
 PF('shoki', .9, .5, stamp=ST_SHOKI, text=T('人だけがいても', '刃は光らない')),
 flow(hi=[0, 1, 2, 3], note='4つの説は1本の線でつながっていく'),
 CARD('それでも、', 'わからないことは多い。'),
 P('kameoka', KAMEOKA, (3200, 2600), text=T('よい石の出る山の多くは', 'すでに閉じられた')),
 P('kameoka', KAMEOKA, (2600, 2200), text=T('掘り口の場所さえ', '忘れられた産地も')),
 CARD('確かめたくても、', '肝心の石が手に入らなくなりつつある。'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 09 最後の山で (247-300)
 CH('09', '最後の山で', '砥石のいま', BG_KA),
 mtl([], note='かつて亀岡の一帯には、砥石の工場が数十軒も並んでいたという'),
 mtl([hi_(E1890)]),
 grains(synth=1, labels=[LB('品質がそろい', 1300, 360), LB('手頃で、いつでも買える', 1300, 430, hi=1)]),
 grains(synth=1, labels=[LB('粗さは', 1300, 360), LB('数字で示される', 1300, 430, hi=1)]),
 stone(labels=[LB('石の顔色を', LX - 160, 860), LB('読む必要がなくなった', LX - 160, 920, hi=1)]),
 PF('knife', .85, .7, stamp=ST_KNIFE, text=T('台所には', '錆びにくい包丁が増えた')),
 CARD('刃を替えて使い捨てる道具も', '広まっていく。'),
 stroke(labels=[LB('時間をかけて選び', LX - 100, 330), LB('時間をかけて研ぐ', LX - 100, 400, hi=1)]),
 PF('st_village', 1.0, .85, stamp=ST_ALBUM, text=T('そういう暮らしが', '少しずつ遠ざかる')),
 P('kameoka', KAMEOKA, (3000, 2400), text=T('山は', '次々に閉じられた')),
 mtl([E1890, hi_(E2020)]),
 strata(seam=1, seamlab='層を見分け、傷つけずに割り取る技'),
 strata(seam=1, seamlab='掘り方を知る人がいなくなれば'),
 P('nwmount', None, (NM, 17000), text=T('ほんのわずかな人の手で', '支えられている')),
 CARD('それでも、', '道は途切れていない。'),
 CARD('亀岡市の天然砥石館には、', 'およそ200種の砥石。', bg=BG_KA, gold=1),
 stroke(labels=[LB('訪れた人が', LX - 100, 330), LB('自分の手で包丁を研ぐ', LX - 100, 400, hi=1)]),
 CARD('海外からも、', 'この石を求める人がいる。'),
 P('kameoka', KAMEOKA, (2400, 1900), text=T('ポーランド出身の愛好家', '亀岡の採掘の現場へ')),
 AZ('chain', '仕上げにこの石を選ぶ職人', steps=TOOLS, dt=.3),
 PF('totomi', .85, .75, stamp=ST_TOTOMI, text=T('仕上げにこの石を選ぶ職人は', '今もいる')),
 AZ('chain', '使い分ける', steps=[{'label': '人造の砥石で\n整える', 'col': '#F0F0F2'}, {'label': '天然の石で\n仕上げる', 'col': '#D8CFB8'}], dt=.4),
 AZ('chain', '使い分ける', steps=[{'label': '人造の砥石で\n整える', 'col': '#F0F0F2'}, {'label': '天然の石で\n仕上げる', 'col': '#D8CFB8'}], hi=[0, 1], dt=.4),
 stroke(drops=1, sound=1, labels=[LB('水で濡らし、刃を当て', LX - 100, 330), LB('耳を澄ませる', LX - 100, 400, hi=1)]),
 PF('shoki', .8, .5, stamp=ST_SHOKI, text=T('その姿は', '昔の職人とほとんど変わらない')),
 PF('kitchen', .85, .7, stamp=ST_KITCHEN, text=T('昔の家には', 'たいてい砥石が1つ')),
 stone(worn=1, k='流しの隅の砥石（模式図）', labels=[LB('真ん中のへこんだ', LX - 160, 860), LB('四角い石', LX - 160, 920, hi=1)]),
 stroke(sound=1, labels=[LB('日曜日の朝', LX - 100, 330), LB('包丁を研ぐ音', LX - 100, 400, hi=1)]),
 edge(1, [LB('トマトの皮が', LX, 400), LB('すっと離れる', LX, 470, hi=1)]),
 PF('st_farm', 1.0, .85, stamp=ST_ALBUM, text=T('そんな光景を', '覚えているかたも')),
 stone(worn=1, k='流しの隅の砥石（模式図）', labels=[LB('へこんだ砥石は', LX - 160, 860), LB('その家の年月を映す', LX - 160, 920, hi=1)]),
 stone(worn=1, k='流しの隅の砥石（模式図）', labels=[LB('何百回、何千回', LX - 160, 860), LB('当てた分だけ薄くなる', LX - 160, 920, hi=1)]),
 strata(slab=1, labels=[LB('3万年の海の時間を', 260, 860, s=34), LB('家族の暮らしが使っていた', 260, 920, hi=1, s=34)]),
 PF('whetrazor', .8, .68, stamp=ST_WR, text=T('古びた石が', 'まるで違うものに見える')),
 PF('knife', .8, .66, stamp=ST_KNIFE, text=T('切れる刃物は', '食べ物をおいしく\n木の肌を美しく')),
 PF('kinkaku', .85, .72, stamp=ST_KINKAKU, text=T('褒められるのは', '料理であり、建物')),
 stone(labels=[LB('砥石の名が', LX - 160, 860), LB('呼ばれることはまずない', LX - 160, 920, hi=1)]),
 P('nwmount', None, (NM, 18000), text=T('すごいと', '声高に言う必要はない')),
 PF('st_men', .9, .78, stamp=ST_ALBUM, text=T('人の仕事にも', '似たところがある')),
 PF('st_men', .8, .7, stamp=ST_ALBUM, text=T('表に立つ人と', '切れ味を支える人')),
 stone(worn=1, k='流しの隅の砥石（模式図）', labels=[LB('よい仕事の陰で', LX - 160, 860), LB('黙ってすり減っていく石', LX - 160, 920, hi=1)]),
 P('kyotonw', None, (NM, 19000), text=T('それだけを', '覚えておきたい')),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0]),
 th4('あなたはどの説？', hi=[1]),
 th4('あなたはどの説？', hi=[2]),
 th4('あなたはどの説？', hi=[3]),
 COMMENT('あなたのお考えを', 'コメント欄でお聞かせください'),
 COMMENT('砥石の思い出もお待ちしています', '研ぐ姿を覚えているかたのお話も'),
 stone(wet=1, labels=[LB('古い砥石を水で濡らし', LX - 160, 860), LB('色の変わる様子を眺める', LX - 160, 920, hi=1)]),
 sea(rad=1, pile=1, labels=[LB('浮かぶ模様は', LX - 60, 330), LB('遠い昔の海の底の景色', LX - 60, 400, hi=1)]),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 CARD('それではまた、', '次の謎で。', bg=B('kyotonw', None, 22000, .4)),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {20: '01', 53: '02', 83: '03', 130: '04', 151: '05', 177: '06', 203: '07', 230: '08', 247: '09'}
for n, num in CHK.items(): assert S[n - 1].get('num') == num, (n, num, S[n - 1])

# a card without a picture of its own shows the last picture faintly behind it (owner's note: brighter, more pictures)
last = None
for s in S:
    if s.get('layout') == 'photo': last = B(s['img'], s.get('at'), s['span'][0], .3)
    elif s.get('bg'): last = s['bg']
    elif s.get('layout') == 'card' and last: s['bg'] = dict(last, a=.3)

def credit(imgs):
    g = [i for i in imgs if i in GSI_KEYS]; ph = [PHOTO[i] for i in imgs if i in PHOTO]
    return '・'.join((['出典：国土地理院（空中写真）'] if g else []) + ph)
def fit(k, sp):
    if k not in A or A[k]['z'] is not None: return sp
    return min(sp, int(A[k]['w'] * .98), int(A[k]['h'] * 16 / 9 * .98))
def resolve(s):
    if s.get('layout') == 'photo' and s.get('at') is None: s['at'] = ctr(s['img'])
    if s.get('bg') and s['bg'].get('at') is None: s['bg'] = dict(s['bg'], at=ctr(s['bg']['img']))
    return s
for i, (s, l) in enumerate(zip(S, lines)):
    s = S[i] = resolve(dict(s))
    for k in [k for k, v in s.items() if v is None]: s.pop(k)
    if s.get('layout') == 'photo':
        assert s['img'] in A, s['img']
        s['span'] = [fit(s['img'], v) for v in s['span']]
    if s.get('bg'): s['bg'] = dict(s['bg'], span=fit(s['bg']['img'], s['bg']['span']))
    imgs = [i for i in [s.get('img')] + ([s['bg']['img']] if s.get('bg') else []) if i]
    if imgs:
        c = credit(imgs); keep = s.get('source', '')
        s['source'] = (keep + '・' + c) if keep and not keep.startswith('出典：国土地理院') else c
    t = say(l['id'], l['text'])
    if t != l['text']: s['say'] = t
ALWAYS = {'timeline', 'bars', 'aizome', 'toishi'}
def same_picture(a, b):
    if a['layout'] != b['layout']: return False
    if a['layout'] == 'photo': return a['img'] == b['img']
    if a['layout'] == 'map': return a['view'] == b['view']
    if a['layout'] in ALWAYS: return a.get('axis') == b.get('axis') and a.get('mode') == b.get('mode') and a.get('kicker', '') == b.get('kicker', '')
    if a['layout'] in ('rows', 'theories'): return a.get('kicker') == b.get('kicker')
    return False
for a, b in zip(S, S[1:]):
    if same_picture(a, b):
        b['cont'] = True
        if 'bg' in a: b['bg'] = a['bg']
        elif 'bg' in b: b.pop('bg')
        if a.get('source') and not b.get('source'): b['source'] = a['source']
used = sorted({PHOTO[s['img']] for s in S if s.get('img') in PHOTO} | {PHOTO[s['bg']['img']] for s in S if s.get('bg') and s['bg']['img'] in PHOTO})
artists = sorted({re.sub(r'^(画像|写真)：(.*?)・.*', r'\2', c) for c in used if '：' in c and '・' in c and not c.startswith('画像：メトロ')})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '京都の天然砥石の謎', 'title_en': 'Kyoto Whetstones: Why Mountain Stone Sharpens Steel', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・絵画・彫刻・考古資料・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館、シカゴ美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。浮世絵・絵画・写真は参考の資料で、京都の砥石や採掘の現場そのものではありません',
                   '音声　VOICEVOX:青山龍星',
                   '砥石・刃先・刃物の断面・海の底・放散虫・地層・粒・研ぐ様子の図は、台本をもとにした模式図です。色や形は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
