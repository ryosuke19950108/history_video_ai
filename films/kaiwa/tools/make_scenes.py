#!/usr/bin/env python3
"""Scene assignment for 海を越えた貝の腕輪 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(shell is this film's addition: the オオツタノハ limpet and its bracelet as a schematic; grid takes its rows/columns from scenes.json `grid`).
Pictures: GSI aerials, and public-domain / CC0 artworks from The Metropolitan Museum of Art and the Art Institute of Chicago
(Wikimedia Commons refused downloads from this environment on 2026-11-29). Owner's notes (2026-11-28): brighter picture,
pictures that match each sentence, more photos and footage."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon): GSI place-name search (msearch.gsi.go.jp); distances in the script checked by great-circle distance (FACTS.md)
KASORI = [35.6232, 140.1649]; MIYAKE = [34.086, 139.52]; MIKURA = [33.878, 139.605]; HACHIJO = [33.108, 139.797]; MOTO = [34.752, 139.357]
OSHIMA = [34.74, 139.40]; TORI = [30.483, 140.303]; TAKARA = [29.143, 129.208]; OSUMI = [30.45, 130.55]; MIURA = [35.20, 139.65]
NATA = [34.995, 139.86]; ICHIHARA = [35.50, 140.12]; FUNABASHI = [35.71, 139.99]; HIGASHIMYO = [33.27, 130.33]; OKINAWA = [26.5, 128.0]
KOZU = [34.21, 139.15]; ONOHARA = [34.04, 139.38]; TAIWAN = [24.6, 121.85]; YONAGUNI = [24.46, 123.0]; AICHI = [35.0, 137.2]; HOKKAIDO = [43.0, 142.6]
KAGOSHIMA = [31.597, 130.557]; TOKYO = [35.681, 139.767]; COCOMA = [34.055, 139.53]
GSI_KEYS = ('kasori_z17', 'bay_z13', 'oshima_z13', 'motomachi_z16', 'miyake_z13', 'mikura_z13', 'takara_z13', 'hachijo_z13', 'miura_z13', 'tateyama_z13')
JA = {'Utagawa Hiroshige': '歌川広重', 'Kitagawa Utamaro': '喜多川歌麿', 'Katsushika Hokusai': '葛飾北斎', 'Suzuki Harunobu': '鈴木春信'}
PHOTO = {}   # filled from SOURCES.jsonl (pictures without geography)
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if not r['source'].startswith('GSI'):
        c = r['credit']
        for en, ja in JA.items(): c = c.replace(en, ja)
        PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c
A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'
IZU = {'c': [34.2, 139.75], 'w': 8}; IZUW = {'c': [32.9, 139.9], 'w': 13.5}; KANTO = {'c': [35.3, 139.95], 'w': 2.4}
SOUTH = {'c': [32.0, 134.6], 'w': 17}; EAST = {'c': [38.5, 138.5], 'w': 20}; BIG = {'c': [35.0, 135.5], 'w': 24}; OKI = {'c': [31.0, 133.5], 'w': 22}
TWN = {'c': [24.4, 122.4], 'w': 4.5}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), fb=None, **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), 'fb': fb, **kw}
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def BARS(kicker, items, bg=None, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def CALC(kicker, rows, bg=None, **kw): return {'layout': 'calc', 'kicker': kicker, 'rows': rows, 'bg': bg, **kw}
def ROWS(kicker, rows, bg=None, **kw): return {'layout': 'rows', 'kicker': kicker, 'rows': [r if isinstance(r, dict) else {'k': r[0], 'v': r[1] if len(r) > 1 else '', 'hi': len(r) > 2} for r in rows], 'bg': bg, **kw}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'ago', 'bg': kw.pop('bg', None), **kw}
def B(img, at, span, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def SHELL(mode='top', **kw): return {'layout': 'shell', 'mode': mode, 'bg': None, **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def AI(*lines, n=None, **kw): return CARD(*lines, kicker='AIの判定' + (' · 検証' + str(n) if n else ''), **kw)
def ASK(n, bg=None): return CARD('AIの判定は、', 'こうでした。', kicker='検証' + str(n), bg=bg)
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}

BG_KASORI = B('kasori_z17', KASORI, 1600); BG_OSHIMA = B('oshima_z13', OSHIMA, 30000); BG_MIYAKE = B('miyake_z13', MIYAKE, 30000)
BG_TAKARA = B('takara_z13', TAKARA, 30000); BG_SHELLS = B('sb7', None, 2200, .3)
STAMP_UTA = '喜多川歌麿「潮干のつと」（1789年ごろ）'

# the spine: five candidates × four measures, 5 points each
SC = {'0,0': 1, '0,1': 1, '0,2': 5, '0,3': 1, '1,0': 4, '1,1': 1, '1,2': 1, '1,3': 2, '2,0': 4, '2,1': 1, '2,2': 2, '2,3': 3,
      '3,0': 5, '3,1': 2, '3,2': 3, '3,3': 3, '4,0': 4, '4,1': 5, '4,2': 4, '4,3': 4}
def cells(*keys): return {k: SC[k] for k in keys}
ROW = lambda r: [f'{r},{j}' for j in range(4)]
DONE0 = ROW(0); DONE1 = DONE0 + ROW(1); DONE2 = DONE1 + ROW(2); DONE3 = DONE2 + ROW(3); ALL = DONE3 + ROW(4)
def GRID(have, new=(), hi=None, **kw): return {'layout': 'grid', 'cells': cells(*have, *new), 'new': list(new), 'hi': hi, 'bg': None, **kw}
CANDS = [{'k': '候補 1', 'name': '昔は\n関東にいた'}, {'k': '候補 2', 'name': '南の島から\n運ばれた'}, {'k': '候補 3', 'name': '自分で\n採りに行った'},
         {'k': '候補 4', 'name': '島の人が\n作って運んだ'}, {'k': '候補 5', 'name': '？'}]
def cands(hi=None, k=5): return THEO('運び手 · 5つの候補', [c for c in CANDS[:k]], hi=[hi] if hi is not None else None)
RULES = [('物差し 1', '貝のすみかと合うか'), ('物差し 2', '作りかけの出る場所と合うか'), ('物差し 3', '距離と海に無理がないか'), ('物差し 4', '数の少なさと広がりを説明できるか')]
def rules(n, hi=None): return ROWS('4つの物差し · 各5点', [(k, v, True) if i == hi else (k, v) for i, (k, v) in enumerate(RULES[:n])])
WEAK = [('弱点 1', '今の生息地が昔も同じとは限らない'), ('弱点 2', '作った跡は大島だけ · 30点ほど'), ('弱点 3', '加曽利の腕輪そのものは未分析'), ('弱点 4', '距離も舟の速さも目安')]
def weak(n, hi): return ROWS('この結論の弱いところ', [(k, v, True) if i == hi else (k, v) for i, (k, v) in enumerate(WEAK[:n])])
KASORI_PL = PL(KASORI, '加曽利貝塚', 1, col='gold', sub='千葉市')
LIVE = [PL(HACHIJO, '八丈島', 1, sub='2007年'), PL(ONOHARA, '大野原島', -1, sub='2008年'), PL(MIKURA, '御蔵島', 1, sub='2009年')]
OLD3 = [PL(TAKARA, 'トカラ列島', -1), PL(OSUMI, '大隅諸島', -1), PL(TORI, '伊豆諸島の鳥島', 1)]
TL_USE = lambda ev=(), **kw: TL('オオツタノハの貝輪が使われた期間（忍澤氏）', [-8000, 0], 1000, [{'y': -7000, 'label': '始まり', 'sub': '縄文時代早期', 'side': 1}, {'y': -1300, 'label': '終わり', 'sub': '古墳時代の終わり', 'side': 1}, *ev], **kw)
TL_KASORI = lambda hi: TL('加曽利貝塚', [-6000, -2000], 500, [{'y': -5000, 'label': '北貝塚ができはじめる', 'sub': '縄文時代中期', 'side': 1, 'hi': hi == 0}, {'y': -4000, 'label': '南貝塚がいちばん大きく', 'sub': '縄文時代後期', 'side': -1, 'hi': hi == 1}])
TL_ERA = lambda **kw: TL('時代の欄（おおよその年代）', [-5500, -1500], 500, [{'y': -5000, 'label': '加曽利 · 北貝塚の腕輪', 'sub': '縄文時代中期', 'side': 1}, {'y': -4000, 'label': '加曽利 · 南貝塚の腕輪', 'sub': '縄文時代後期', 'side': -1}, {'y': -2200, 'label': 'ココマ遺跡', 'sub': '弥生時代中期', 'side': -1, 'hi': True}], **kw)
TL_SHIMO = lambda ev=(): TL('下高洞遺跡の貝の層（おおよその年代）', [-5500, -1500], 500, [{'y': -4000, 'label': '加曽利 · 南貝塚', 'sub': '約4000年前', 'side': 1}, *ev], spans=[{'from': -4400, 'to': -2400, 'label': '貝の層 · 縄文時代後期〜晩期', 'hi': True}])
SHIMO_LAYERS = [{'label': '今の地面', 'h': 40, 'col': '#4A3A26'}, {'label': '火山灰の層', 'sub': '地表から約2m', 'h': 160, 'col': '#8E8268', 'ash': 1},
                {'label': '貝の層', 'sub': '厚さ約1m', 'h': 100, 'col': '#B9AC90'}, {'label': 'さらに下の地層', 'h': 90, 'col': '#3A2C1E'}]
def SEC(**kw): return {'layout': 'section', 'mode': 'layers', 'kicker': kw.pop('kicker', '下高洞遺跡の地層（模式図）'), 'layers': SHIMO_LAYERS, 'bg': None, **kw}
CHAIN = [MIKURA, MOTO, MIURA, KASORI]

S = [
 # 0 はじめに (1-11)
 MAP(IZU, places=[KASORI_PL, PL(MIYAKE, '三宅島', 1)], routes=[RT(MIYAKE, KASORI, '181km', col='gold', dashed=1, t=.6, lat=[34.85, 139.95])], note='いちばん近い生息地からの直線距離'),
 SHELL('top', kicker='オオツタノハ（模式図）', labels=[{'text': 'オオツタノハ', 'sub': '関東の海岸には生きた姿がない', 'dx': 300, 'dy': -200, 'lx': 180, 'ly': -120}]),
 P('kasori_z17', KASORI, (1700, 1400), text=T('千葉市 · 加曽利貝塚', '日本最大級の貝塚')),
 CARD('誰が、どうやって', '運んだのか。', bg=BG_KASORI),
 P('miyake_z13', MIYAKE, (34000, 30000), text=T('貝のすみかの調査と', '島の遺跡の記録を全部並べる')),
 cands(),
 CARD('AIの判定は、', '動画の最後に。'),
 CARD('いちばん高い点は、', '最初に思い浮かべた運び手ではない。', fs=62),
 COMMENT('あなたの予想は？', '動画を見る前に、コメント欄へ一言'),
 THEO('あなたの予想は？', [{'k': 'A', 'name': '自分で島へ\n採りに行った'}, {'k': 'B', 'name': '誰かから\n手に入れた'}]),
 COMMENT('最後に答え合わせ', 'AIの答えと比べてみてください'),
 # 1 貝塚と貝の腕輪 (12-37)
 CARD('舞台になる貝塚と', '貝の腕輪をおさらい。', kicker='まずは', bg=BG_KASORI),
 MAP(KANTO, places=[KASORI_PL], note='千葉市若葉区'),
 P('kasori_z17', KASORI, (1500, 1250), text=T('北貝塚 直径140m · 南貝塚 長さ190m', 'ドーナツとひづめの形')),
 TL_KASORI(0),
 TL_KASORI(1),
 BARS('加曽利貝塚に積もった貝（報告）', [{'label': 'イボキサゴ', 'value': 80, 'text': '8割以上', 'hi': True}, {'label': 'ほかの貝', 'value': 20, 'text': '2割足らず'}], max=100),
 P('shiohi', stamp='歌川広重「芝浦の潮干狩り」（江戸時代）', text=T('東京湾の干潟', 'いくらでも採れた貝')),
 BARS('縄文時代の貝塚', [{'label': '千葉県', 'value': 30, 'text': '700か所以上 · およそ30%', 'hi': True}, {'label': 'ほかの都道府県', 'value': 70, 'text': 'およそ70%'}], max=100),
 P('sb3', stamp=STAMP_UTA, text=T('千葉の海辺', '貝に困ることのない土地')),
 SHELL('ring', kicker='貝輪（模式図）', labels=[{'text': '貝輪', 'sub': '貝殻で作った腕輪', 'dx': 320, 'dy': -190, 'lx': 230, 'ly': -120}]),
 SHELL('cut', kicker='貝輪の作りかた（模式図）', cut_at=.3, note='真ん中をくりぬいて輪にする · 古代のブレスレット'),
 ROWS('貝輪の材料（忍澤成視氏）', [('はじめ', 'アカガイ · サルボウガイ', True)], bg=BG_SHELLS),
 ROWS('貝輪の材料（忍澤成視氏）', [('はじめ', 'アカガイ · サルボウガイ'), ('縄文時代の後半', 'ベンケイガイが主役', True)], bg=BG_SHELLS),
 ROWS('ベンケイガイが選ばれた理由', [('大きさ · 重さ', 'ほどよい'), ('丈夫で', '集めやすい', True)], bg=BG_SHELLS),
 CARD('毛色の違う貝輪が、', 'ごく少しだけ。', kicker='ところが'),
 SHELL('top', kicker='オオツタノハ（模式図）', labels=[{'text': 'オオツタノハ', 'dx': 300, 'dy': -200, 'lx': 180, 'ly': -120, 'hi': 1}]),
 BARS('加曽利貝塚のオオツタノハの貝輪（忍澤氏の本の写真）', [{'label': '北貝塚 · 縄文時代中期', 'value': 2, 'text': '2点'}, {'label': '南貝塚 · 縄文時代後期', 'value': 4, 'text': '4点', 'hi': True}], max=5),
 SHELL('top', kicker='カサガイの仲間（模式図）', labels=[{'text': '笠のような形の殻が1枚', 'dx': 300, 'dy': -200, 'lx': 180, 'ly': -120}]),
 SHELL('top', kicker='日本のカサガイで最大（模式図）', labels=[{'text': '殻の長さ 最大10cmほど', 'dx': 0, 'dy': 300, 'lx': 0, 'ly': 250, 'al': 'left', 'hi': 1}]),
 P('ama', stamp='葛飾北斎「百人一首うばがゑとき」より（江戸時代）', text=T('すみか', '波が激しく打ちつける岩場')),
 SHELL('inner', kicker='殻の内側（模式図）', labels=[{'text': '紫がかった褐色の縁取り', 'dx': 330, 'dy': 170, 'lx': 250, 'ly': 150, 'hi': 1}]),
 SHELL('inner', kicker='忍澤氏の見かた', labels=[{'text': '紫がかった褐色の縁取り', 'dx': 330, 'dy': 170, 'lx': 250, 'ly': 150}, {'text': 'ほかの貝にない模様と色合い', 'sub': '珍しさが最大の魅力', 'dx': -360, 'dy': -230, 'lx': -200, 'ly': -120, 'al': 'right', 'hi': 1, 't': .4}]),
 TL_USE(),
 TL_USE(),
 TL_USE(spans=[{'from': -7000, 'to': -1300, 'label': '5700年', 'hi': True}]),
 CARD('これほど長く選ばれた貝は、', 'ほかにない。', kicker='使い道は腕輪だけ'),
 # 2 謎 (38-53)
 CARD('なぜ、この貝の出どころが', '謎になったのか。', fs=64),
 CARD('理由は、', '図鑑にあった。'),
 MAP(SOUTH, places=[dict(p, t=.4 + i * .3) for i, p in enumerate(OLD3)], note='昔の図鑑のオオツタノハの分布 · 3か所だけ'),
 MAP(SOUTH, places=OLD3, routes=[{'pts': [[30, 126.5], [30, 143]], 'dashed': 1, 'noarrow': 1, 'col': 'teal', 'wd': 2, 'label': '北緯30度', 'lat': [30.25, 141.0], 't': .3}], note='どれも北緯30度に近い南の海'),
 MAP(EAST, regions=[{'at': [38.5, 140.0], 'rx': 4.5, 'ry': 4.2, 'label': '東日本', 'rot': -.6}], note='貝輪は東日本からたくさん'),
 MAP(EAST, regions=[{'at': [38.5, 140.0], 'rx': 4.5, 'ry': 4.2, 'rot': -.6}], places=[PL(AICHI, '愛知県', -1), PL(HOKKAIDO, '北海道', 1)], note='縄文時代のものだけで ほぼ200点'),
 MAP(BIG, regions=[{'at': [31.0, 132.5], 'rx': 4, 'ry': 2.2, 'label': '貝のすむ海', 'col': 'teal'}, {'at': [38.0, 140.0], 'rx': 4.5, 'ry': 4.0, 'label': '腕輪の出る土地', 'rot': -.6}]),
 ROWS('研究の歩み', [('1980年', '今橋浩一氏の論文', True)]),
 ROWS('今橋浩一氏（1980年）', [('出土する数', '少ない'), ('広がり', '飛び抜けて広い', True)]),
 ROWS('今橋浩一氏（1980年）', [('出土する数', '少ない'), ('広がり', '飛び抜けて広い'), ('ベンケイガイなど', 'まるで違うあり方', True)]),
 ROWS('研究の歩み', [('1980年', '今橋浩一氏 · 数と広がりの食い違い'), ('1988年', '金子浩昌氏 · 伊豆諸島が供給元？', True)]),
 ROWS('研究の歩み', [('1980年', '今橋浩一氏 · 数と広がりの食い違い'), ('1988年', '金子浩昌氏 · 伊豆諸島が供給元？'), ('1994年', '橋口尚武氏 · 東の貝の道', True)]),
 CARD('それでも、', '決着はつかない。'),
 MAP(IZUW, places=[KASORI_PL, PL(OSHIMA, '伊豆大島', -1), PL(MIYAKE, '三宅島', -1), PL(HACHIJO, '八丈島', -1), PL(TORI, '鳥島', 1, col='gold', sub='生きた貝が確かめられていた')], note='伊豆諸島 · 当時分かっていた生息地'),
 THEO('説は割れたまま', [{'k': '説 1', 'name': '昔は\n関東にもいた'}, {'k': '説 2', 'name': '南の島から\n運ばれた'}, {'k': '説 3', 'name': '自分で\n採りに行った'}]),
 THEO('説は割れたまま', [{'k': '説 1', 'name': '昔は\n関東にもいた'}, {'k': '説 2', 'name': '南の島から\n運ばれた'}, {'k': '説 3', 'name': '自分で\n採りに行った'}]),
 # 3 ルール (54-63)
 CARD('AIに守ってもらった', '2つのルール。', kicker='ルール'),
 ROWS('ルール 1 · 証拠の重み', [('研究者が現地で確かめた調査', '重く見る', True), ('遺跡から実際に出た物', '重く見る', True)]),
 ROWS('ルール 1 · 証拠の重み', [('研究者が現地で確かめた調査', '重く見る'), ('遺跡から実際に出た物', '重く見る'), ('こうだったはずという想像', '軽く扱う', True)]),
 CARD('現場に残った足跡と、', 'あとから聞いたうわさ話。', kicker='たとえるなら'),
 CARD('すべての候補に、', '同じ4つの物差し。', kicker='ルール 2'),
 rules(2),
 rules(4),
 GRID([], kicker='採点表 · 各5点・合計20点'),
 GRID([], kicker='点数の低そうな候補から順に'),
 GRID([], kicker='1位の候補は最後まで伏せる'),
 # 4 検証1 昔は関東にいた (64-90)
 CH('01', '昔は関東にいた', '検証1', B('tateyama_z13', NATA, 30000)),
 cands(0, 1),
 CARD('この説の言い分は、', 'もっとも。', kicker='検証1 · 昔は関東にいた'),
 P('bay_z13', [35.55, 140.05], (30000, 26000), text=T('縄文時代の暖かい時期', '海が陸の奥まで入りこんだ')),
 CARD('貝の分布も、', '時代によって動く。'),
 MAP(OKI, places=[PL(OKINAWA, '沖縄の島々', 1, col='gold', sub='およそ5000年前まで'), KASORI_PL], note='黒住耐二氏（国立歴史民俗博物館 · 2024年の研究報告）'),
 MAP(OKI, places=[PL(OKINAWA, '沖縄の島々', 1, col='gold', sub='今はいないが、昔はいた'), KASORI_PL]),
 MAP(KANTO, places=[KASORI_PL], regions=[{'at': [34.95, 139.9], 'rx': .35, 'ry': .2, 'label': '関東の岩場？', 'col': 'teal', 'ly': 70}], note='近くで採れたなら、海を渡らなくてよい'),
 CARD('関東の貝塚から出る', '貝の顔ぶれを確かめる。', kicker='AIの確認'),
 P('tateyama_z13', NATA, (30000, 26000), rings=[{'at': NATA, 'r': 40, 'label': '鉈切洞窟', 'sub': '館山市 · 縄文時代後期', 'side': -1, 'col': 'gold'}]),
 P('tateyama_z13', NATA, (24000, 20000), text=T('外海に面した岩場', '岩場の貝を食べた人々')),
 ROWS('鉈切洞窟の主な貝（忍澤氏）', [('サザエ', ''), ('イボニシ', ''), ('アワビ', ''), ('カサガイの仲間', 'マツバガイ')], gap=110, bg=BG_SHELLS),
 ROWS('鉈切洞窟の主な貝（忍澤氏）', [('サザエ', ''), ('イボニシ', ''), ('アワビ', ''), ('カサガイの仲間', 'マツバガイ'), ('オオツタノハ', '名前がない', True)], gap=100, bg=BG_SHELLS),
 ROWS('市原市 · 西広貝塚の主な貝 およそ20種', [('オオツタノハ', '入っていない', True)], bg=BG_SHELLS),
 CARD('今の海を調べた記録も、', '同じ結果。'),
 P('miura_z13', MIURA, (40000, 34000), text=T('横須賀市の博物館（2025年の研究報告）', '三浦半島にはすんでいない')),
 CARD('もう1つ、', '数の問題。'),
 CARD('近くの岩場で採れたなら、', 'もっとたくさん出るはず。'),
 BARS('縄文時代のオオツタノハの貝輪（忍澤氏）', [{'label': '東日本の全体で', 'value': 200, 'text': 'ほぼ200点', 'hi': True}], max=400),
 BARS('縄文時代のオオツタノハの貝輪（忍澤氏）', [{'label': '東日本の全体で', 'value': 200, 'text': 'ほぼ200点', 'hi': True}], max=400, note='近くにいた貝にしては、少なすぎる'),
 ASK(1),
 AI('関東にいた証拠は、', '貝塚からも今の海からも見つからない。', n=1, fs=62),
 CARD('強みは、', '近くて楽だという点だけ。', kicker='昔は関東にいた'),
 GRID([], new=['0,0', '0,1'], hi=0, total=False),
 GRID(['0,0', '0,1'], new=['0,2', '0,3'], hi=0, total=False),
 GRID(DONE0, hi=0, total_at=.2, kicker='昔は関東にいた · 8点'),
 GRID(DONE0, hi=1, kicker='次は · 南の島から'),
 # 5 検証2 南の島から (91-120)
 CH('02', '南の島から運ばれた', '検証2', BG_TAKARA),
 MAP(SOUTH, places=OLD3 + [KASORI_PL], note='昔の図鑑の分布をそのまま信じれば'),
 P('takara_z13', TAKARA, (24000, 20000), text=T('鹿児島県 · トカラ列島', '南の島にはたくさんいた')),
 P('takara_z13', TAKARA, (16000, 13000), text=T('トカラ列島 · 宝島', '大池遺跡（縄文時代）')),
 P('takara_z13', TAKARA, (13000, 11000), text=T('国立歴史民俗博物館', '1993年 · 1994年に発掘')),
 BARS('大池遺跡のオオツタノハ（黒住耐二氏）', [{'label': 'オオツタノハ', 'value': 381, 'text': '381点', 'hi': True}], max=400),
 BARS('大池遺跡のオオツタノハ（黒住耐二氏）', [{'label': 'オオツタノハ', 'value': 381, 'text': '381点', 'hi': True}], max=400, note='1つの遺跡から出た数として最多'),
 BARS('大池遺跡のカサガイの仲間 304個', [{'label': 'オオツタノハ', 'value': 80, 'text': 'およそ80%', 'hi': True}, {'label': 'ほかのカサガイ', 'value': 20, 'text': 'およそ20%'}], max=100),
 SHELL('cut', kicker='大池遺跡 · 貝輪を作った跡（模式図）', cut_at=.2),
 MAP(SOUTH, places=[PL(HIGASHIMYO, '佐賀県 · 東名遺跡', -1, col='gold', sub='縄文時代早期の貝輪 7点')] + OLD3[:2]),
 TL('オオツタノハの貝輪', [-8000, 0], 1000, [{'y': -7000, 'label': '東名遺跡（佐賀県）', 'sub': '今のところ最古の例', 'side': 1, 'hi': True}]),
 P('takara_z13', TAKARA, (20000, 17000), text=T('南の島', '大きな産地だった')),
 CARD('問題になるのは、', '距離。'),
 MAP(SOUTH, places=[PL(TAKARA, '宝島', -1), PL(TORI, '鳥島', 1), KASORI_PL], note='AIの計算 · 緯度と経度から直線距離'),
 MAP(SOUTH, places=[PL(TAKARA, '宝島', -1), PL(TORI, '鳥島', 1), KASORI_PL], routes=[RT(TAKARA, KASORI, 'およそ1250km', col='gold', lat=[31.6, 134.0], t=.2), RT(TORI, KASORI, 'およそ570km', col='teal', lat=[32.6, 140.7], t=1.0)]),
 BARS('直線距離', [{'label': '宝島 → 加曽利貝塚', 'value': 1250, 'text': 'およそ1250km', 'hi': True}, {'label': '東京 → 鹿児島市', 'value': 960, 'text': '約960km'}, {'label': '鳥島 → 加曽利貝塚', 'value': 570, 'text': 'およそ570km'}], max=1300),
 MAP(SOUTH, places=[PL(TAKARA, '宝島', -1), KASORI_PL], routes=[{'pts': [TAKARA, [31.5, 130.4], [33.6, 131.6], [34.2, 134.0], [34.7, 137.0], [35.1, 139.0], KASORI], 'dashed': 1, 'col': 'cream', 'label': '人の手から手へ', 'lat': [34.0, 134.8], 'dur': 2.4}]),
 CARD('産地に近い土地ほど、', '貝輪が多く残るはず。', kicker='その場合'),
 MAP(BIG, regions=[{'at': [33.5, 132.0], 'rx': 4.0, 'ry': 2.0, 'label': '西日本 · まばら', 'col': 'cream'}], places=[PL(TAKARA, '宝島', -1)], note='縄文時代の西日本ではまばら（忍澤氏）'),
 MAP(BIG, regions=[{'at': [33.5, 132.0], 'rx': 4.0, 'ry': 2.0, 'label': '西日本 · まばら', 'col': 'cream'}, {'at': [38.0, 140.0], 'rx': 4.5, 'ry': 4.0, 'label': '東日本 · 多い', 'rot': -.6}], places=[PL(TAKARA, '宝島', -1)]),
 CARD('多い少ないが、', '逆になっている。'),
 ASK(2),
 AI('南の島は確かな産地。', '東日本の出どころには遠すぎる。', n=2),
 CARD('すみかの点は高くても、', 'ほかが伸びない。', kicker='南の島から運ばれた'),
 GRID(DONE0, new=['1,0', '1,1', '1,2'], hi=1, total=False),
 GRID(DONE0 + ['1,0', '1,1', '1,2'], new=['1,3'], hi=1, total_at=.6),
 GRID(DONE1, hi=1, kicker='南の島から · 8点 · 1つ目と同点'),
 GRID(DONE1, kicker='ここまでの2つ · どちらも満点の半分に届かない'),
 CARD('近すぎる説には証拠がなく、', '遠すぎる説は距離が合わない。', fs=62),
 CARD('その中間に、', '答えはあるのか。'),
 # 6 検証3 自分で採りに行った (121-170)
 CH('03', '自分で採りに行った', '検証3', BG_MIYAKE),
 CARD('冒険者のような', '縄文人。', kicker='私たちが最初に思い浮かべる'),
 CARD('この説にも、', '強い材料がある。'),
 BARS('縄文時代の丸木舟（加曽利貝塚博物館の資料）', [{'label': '全国', 'value': 220, 'text': '220例以上'}, {'label': '千葉県の中', 'value': 132, 'text': 'その6割', 'hi': True}], max=230),
 P('kujukuri', stamp='歌川広重「上総 九十九里」（江戸時代）', text=T('関東の縄文人', '舟を使いこなす人々')),
 MAP(IZU, places=[PL(KOZU, '神津島', -1, col='gold', sub='黒曜石の産地'), KASORI_PL], routes=[RT(KOZU, [35.25, 139.2], None, col='cream', dashed=1, t=.5), RT(KOZU, [35.3, 140.0], None, col='cream', dashed=1, t=.7)], note='神津島の黒曜石が本土の各地へ'),
 MAP(IZUW, places=[KASORI_PL, PL(OSHIMA, '伊豆大島', -1), PL(MIYAKE, '三宅島', -1), PL(HACHIJO, '八丈島', -1), PL(TORI, '鳥島', 1, col='gold', sub='生きた貝はここだけ')], note='先ほどお話ししたとおり'),
 CARD('ここで1人の研究者が', '登場する。'),
 ROWS('研究者', [('忍澤成視氏', '千葉県市原市で遺跡の調査', True)]),
 SHELL('cut', kicker='遺跡から出た貝輪のかけら（模式図）', cut_at=0, note='忍澤氏の素朴な疑問'),
 CARD('南の海は、', 'あまりにも遠い。', kicker='忍澤氏の疑問'),
 MAP(IZU, places=[PL(OSHIMA, '伊豆大島', -1), PL(MIYAKE, '三宅島', -1), PL(MIKURA, '御蔵島', 1), PL(HACHIJO, '八丈島', 1), KASORI_PL], note='伊豆の島々の岩場を、自分の足で'),
 P('hachijo_z13', HACHIJO, (32000, 28000), text=T('八丈島の南の端の磯', '打ち上げられた殻のかけら')),
 P('hachijo_z13', HACHIJO, (26000, 22000), text=T('2007年 · 八丈島', '最初の生きた貝')),
 P('miyake_z13', MIYAKE, (36000, 30000), rings=[{'at': ONOHARA, 'r': 30, 'label': '大野原島', 'sub': '2008年 · 1個', 'side': -1, 'col': 'gold'}], text=T('三宅島の西', '新聞の全国版でも')),
 P('mikura_z13', MIKURA, (16000, 13000), text=T('2009年 · 御蔵島', None, '5', '個', '生きた貝')),
 MAP(IZUW, places=[KASORI_PL, PL(OSHIMA, '伊豆大島', -1)] + [dict(p, col='gold', t=.3 + i * .3) for i, p in enumerate(LIVE)] + [PL(TORI, '鳥島', 1)], note='図鑑の分布が書き換わった'),
 CARD('AIはすぐに', '距離を計算し直した。', kicker='AIの計算'),
 MAP(IZU, places=[KASORI_PL, PL(MIYAKE, '三宅島', -1), PL(MIKURA, '御蔵島', 1)], routes=[RT(MIYAKE, KASORI, 'およそ181km', col='gold', lat=[34.8, 139.4], al='right', t=.2), RT(MIKURA, KASORI, 'およそ201km', col='teal', lat=[34.6, 140.3], t=.9)]),
 BARS('加曽利貝塚までの直線距離', [{'label': '宝島から', 'value': 1250, 'text': 'およそ1250km'}, {'label': '三宅島から', 'value': 181, 'text': 'およそ181km', 'hi': True}], max=1300, note='一気に約7ぶんの1'),
 CARD('地図の上の直線で、', '舟が通った道のりではない。', kicker='ただし'),
 CARD('では、', '舟で行けるのか。'),
 CARD('目安になる記録が', 'ある。'),
 MAP(TWN, places=[PL(TAIWAN, '台湾', -1), PL(YONAGUNI, '与那国島', 1, col='gold')], routes=[RT(TAIWAN, YONAGUNI, None, col='gold', dashed=1, t=.6, dur=2.0)], note='2019年 · 国立科学博物館のチーム · 丸木舟'),
 MAP(TWN, places=[PL(TAIWAN, '台湾', -1), PL(YONAGUNI, '与那国島', 1, col='gold')], routes=[RT(TAIWAN, YONAGUNI, '5人で · およそ225km · 45時間10分', col='gold', dashed=1, t=0, dur=.1, lat=[24.85, 122.0])]),
 CALC('平均の速さ', [['225km ÷ 45時間10分', '≒ 時速5km']]),
 CALC('この速さを借りると', [['181km ÷ 時速5km', '≒ 36時間'], ['', '休みなしで']]),
 CARD('行けない距離では', 'ない。'),
 CARD('ところが、', '海には流れがある。'),
 MAP(IZU, places=[PL(MIYAKE, '三宅島', -1), PL(MIKURA, '御蔵島', -1), KASORI_PL], bands=[{'pts': [[33.55, 138.6], [33.95, 139.55], [34.25, 140.6], [34.9, 141.4]], 'col': 'teal', 'wd': 22}],
     regions=[{'at': [33.75, 140.6], 'rx': .01, 'ry': .01, 'label': '黒潮', 'col': 'teal'}], note='三宅島と御蔵島のあいだを流れる黒潮（忍澤氏）'),
 CALC('黒潮の速さ（気象庁）', [['速いところで', '毎秒2m以上']]),
 CALC('黒潮の速さ（気象庁）', [['速いところで', '毎秒2m以上'], ['時速にすると', '7km余り'], ['舟をこぐ速さ', '時速およそ5km']], dt=.6),
 CARD('島に着けば拾える', 'ものではない。', kicker='しかも'),
 P('mikura_z13', MIKURA, (14000, 12000), text=T('2022年 · 御蔵島の調査', '忍澤氏たち')),
 CALC('2022年 · 御蔵島の調査', [['調査', '5日間'], ['参加', '延べ17人']]),
 CALC('2022年 · 御蔵島の調査', [['調査', '5日間'], ['参加', '延べ17人'], ['採れた貝', '8個']]),
 SHELL('top', kicker='採るのが難しい（模式図）', labels=[{'text': '岩に張りつく力が強い', 'dx': 320, 'dy': -190, 'lx': 200, 'ly': -110}, {'text': '6割以上の殻が欠けた', 'dx': -340, 'dy': 230, 'lx': -220, 'ly': 140, 'al': 'right', 'hi': 1, 't': 1.0}]),
 CARD('育つのにも、', '時間がかかる。'),
 ROWS('種子島の貝を調べた研究', [('殻の長さ 約9cmの貝', '11歳', True)]),
 CARD('腕輪にできる大きな貝は、', '10年がかりで育つ。'),
 CARD('もう1つ、', '見逃せない点。'),
 SHELL('cut', kicker='自分で採ってきたなら（模式図）', cut_at=.3, note='ムラに削りかすや失敗作が残るはず'),
 ROWS('縄文時代にこの貝輪を作った跡（忍澤氏）', [('関東のムラ', '確かめられていない', True)]),
 ASK(3),
 AI('伊豆の島の貝だった見込みは高い。', '自分で採って作った跡はない。', n=3, fs=62),
 CARD('産地は近づいたのに、', '運び手はまだ見えない。', kicker='自分で採りに行った'),
 GRID(DONE1, new=['2,0', '2,1'], hi=2, total=False),
 GRID(DONE1 + ['2,0', '2,1'], new=['2,2', '2,3'], hi=2, total=False),
 GRID(DONE2, hi=2, total_at=.2, kicker='自分で採りに行った · 10点 · 順位が入れ替わる'),
 GRID(DONE2, hi=3, kicker='次は · 島の人が作って運んだ'),
 # 7 検証4 島の人が作って運んだ (171-198)
 CH('04', '島の人が作って運んだ', '検証4', BG_MIYAKE),
 CARD('採る人と作る人が同じなら、', 'いちばん無駄がない。'),
 P('miyake_z13', MIYAKE, (30000, 26000), text=T('伊豆諸島 · 三宅島', 'これを支える遺跡')),
 P('miyake_z13', COCOMA, (14000, 12000), rings=[{'at': COCOMA, 'r': 34, 'label': 'ココマ遺跡', 'sub': '島の南の海岸（おおよその位置）', 'side': 1, 'col': 'gold'}]),
 P('miyake_z13', COCOMA, (11000, 9500), text=T('高さ約40mの崖のいちばん下', '正面に御蔵島')),
 CALC('2007年の調査', [['掘った土', 'わずか100リットルほど']]),
 CALC('2007年の調査', [['掘った土', 'わずか100リットルほど'], ['オオツタノハ', '少なくとも約40個ぶん']]),
 SHELL('cut', kicker='ココマ遺跡 · 殻のてっぺんや縁のかけら（模式図）', cut_at=0),
 SHELL('cut', kicker='まず殻のてっぺんを打ち抜く（模式図）', cut_at=.4),
 SHELL('ring', kicker='残った輪を磨けば腕輪（模式図）', labels=[{'text': '腕輪', 'dx': 320, 'dy': -190, 'lx': 230, 'ly': -120, 'hi': 1}, {'text': 'てっぺんは捨てる', 'dx': -320, 'dy': 250, 'lx': -60, 'ly': 40, 'al': 'right', 't': 1.0}]),
 SHELL('cut', kicker='腕輪を作るときに出る切れ端（模式図）', cut_at=0),
 CARD('貝のすむ島で、', '腕輪が作られていた。', gold=1, bg=BG_MIYAKE),
 CARD('これで決まり？', bg=BG_MIYAKE),
 CARD('AIは、', '時代の欄に目を止めた。', kicker='ところが'),
 TL_ERA(),
 TL_ERA(),
 TL_ERA(spans=[{'from': -3200, 'to': -2400, 'label': '縄文時代晩期'}]),
 CARD('弥生時代の作業場は、', '縄文時代の証拠にならない。', fs=62),
 CARD('縄文時代の島は', 'どうか。'),
 P('mikura_z13', MIKURA, (12000, 10000), text=T('御蔵島 · 港の近くの崖の上', 'ゾウ遺跡（縄文時代）')),
 P('mikura_z13', MIKURA, (10000, 8500), text=T('竪穴の建物の跡や土器', '島に人が渡っていた')),
 ROWS('忍澤氏自身の書きかた', [('貝輪に関わったかどうか', '今後の関心事', True)]),
 ASK(4),
 AI('筋は通るが、', '縄文時代に島で作った証拠がまだない。', n=4, fs=62),
 CARD('時代さえ合えば、', '満点に近い説。', kicker='島の人が作って運んだ'),
 GRID(DONE2, new=['3,0', '3,1'], hi=3, total=False),
 GRID(DONE2 + ['3,0', '3,1'], new=['3,2', '3,3'], hi=3, total=False),
 GRID(DONE3, hi=3, total_at=.2, kicker='島の人が作って運んだ · 13点 · ここまでの1位'),
 # お願い (199-204)
 COMMENT('少しだけ', 'お願いがあります'),
 COMMENT('次のテーマは', 'コメントを読んで決めています'),
 COMMENT('貝の腕輪のことでも', 'ほかの歴史の謎でも'),
 COMMENT('AIで確かめてほしいことは？', 'ぜひコメントで教えてください'),
 CARD('歴史の謎を、', 'AIと1つずつ確かめる。'),
 CARD('次の検証を見逃さないよう、', 'チャンネル登録を。'),
 # 8 検証5 (205-250)
 CH('05', '最後の候補', '検証5', BG_OSHIMA),
 CARD('AIは、', '視点を変えた。'),
 ROWS('探すものを変える', [('貝がすんでいる島', 'やめる'), ('縄文時代の作りかけが出る場所', '探す', True)]),
 CARD('思いがけない', '島の名前。'),
 MAP(IZU, places=[PL(OSHIMA, '伊豆大島', -1, col='gold', sub='本土にいちばん近い'), PL(MIYAKE, '三宅島', -1), PL(MIKURA, '御蔵島', 1), KASORI_PL]),
 P('motomachi_z16', MOTO, (3200, 2700), text=T('伊豆大島 · 元町港の近く', '下高洞遺跡')),
 P('motomachi_z16', MOTO, (2600, 2200), text=T('1985年', 'ごみを埋める穴を掘っていて偶然')),
 SEC(show=4, hi=2),
 P('motomachi_z16', MOTO, (2200, 1900), text=T('伊豆諸島で初めての貝塚', '今は東京都の史跡')),
 TL_SHIMO(),
 BARS('下高洞遺跡のオオツタノハ', [{'label': 'オオツタノハ', 'value': 30, 'text': '30点ほど', 'hi': True}], max=40),
 SHELL('cut', kicker='下高洞遺跡 · 殻のてっぺんや縁のかけら（忍澤氏 2001年 · 模式図）', cut_at=0),
 ROWS('縄文時代にこの貝輪を作った跡（忍澤氏）', [('関東のムラ', '確かめられていない'), ('伊豆大島', '確かめられている · 今のところここだけ', True)]),
 CARD('ここに、', '大きな矛盾がある。', kicker='ところが'),
 MAP(IZU, places=[PL(HACHIJO, '八丈島', 1, col='gold', sub='生きた貝'), PL(MIYAKE, '三宅島', -1, col='gold', sub='生きた貝'), PL(MIKURA, '御蔵島', 1, col='gold', sub='生きた貝'), PL(OSHIMA, '伊豆大島', -1)]),
 MAP(IZU, places=[PL(HACHIJO, '八丈島', 1, col='gold', sub='生きた貝'), PL(MIYAKE, '三宅島', -1, col='gold', sub='生きた貝'), PL(MIKURA, '御蔵島', 1, col='gold', sub='生きた貝'), PL(OSHIMA, '伊豆大島', -1, sub='入っていない')]),
 MAP(IZU, places=[PL(MIYAKE, '三宅島', -1), PL(MOTO, '大島 · 元町', -1, col='gold')], routes=[RT(MIYAKE, MOTO, 'およそ76km', col='gold', lat=[34.42, 139.5], t=.3)]),
 CARD('貝が確かめられていない島で、', '貝輪が作られていた。', fs=64),
 MAP(IZU, places=[PL(MIYAKE, '採る島', -1, col='teal', sub='三宅島 · 御蔵島'), PL(MOTO, '作る島', -1, col='gold', sub='伊豆大島')]),
 ROWS('下高洞遺跡から一緒に出た土器', [('東海', ''), ('中部', ''), ('関東', '', True)]),
 CARD('いろいろな土地の人が', '出入りする島。', bg=BG_OSHIMA),
 MAP(IZU, places=[PL(MOTO, '大島 · 元町', -1, col='gold'), PL(MIURA, '三浦半島', -1)], routes=[RT(MOTO, MIURA, 'およそ50km', col='gold', lat=[35.0, 139.6], t=.3)]),
 MAP(IZU, places=[PL(MIKURA, '採る', 1, col='teal'), PL(MOTO, '作る', -1, col='gold'), PL(MIURA, '渡る', -1), PL(KASORI, '使う', 1, col='gold')],
     routes=[RT(CHAIN[0], CHAIN[1], None, col='teal', t=.2), RT(CHAIN[1], CHAIN[2], None, col='gold', t=.9), RT(CHAIN[2], CHAIN[3], None, col='cream', t=1.6)]),
 MAP(IZU, places=[PL(MIKURA, '採る', 1, col='teal'), PL(MOTO, '作る', -1, col='gold'), PL(MIURA, '渡る', -1), PL(KASORI, '使う', 1, col='gold')],
     routes=[RT(CHAIN[0], CHAIN[1], None, col='teal', t=0, dur=.1), RT(CHAIN[1], CHAIN[2], None, col='gold', t=0, dur=.1), RT(CHAIN[2], CHAIN[3], None, col='cream', t=0, dur=.1)], note='中継ぎの島'),
 CARD('広がった時期も', '合う。'),
 MAP(EAST, regions=[{'at': [38.5, 140.0], 'rx': 4.8, 'ry': 4.6, 'label': '東海から北海道まで', 'rot': -.6}], note='縄文時代後期の前半に一気に（忍澤氏）'),
 TL_SHIMO([{'y': -4200, 'label': '一気に広がる', 'sub': '縄文時代後期の前半', 'side': -1, 'hi': True}]),
 CARD('後の時代にも、', 'よく似た形。'),
 P('miura_z13', [35.15, 139.64], (34000, 30000), text=T('三浦半島の南側', None, '50', 'か所', '弥生〜古墳時代の洞穴の遺跡')),
 P('miura_z13', [35.15, 139.64], (28000, 24000), text=T('そのうち数か所から', '磨く前のオオツタノハの腕輪')),
 MAP(IZU, places=[PL(MOTO, '伊豆大島', -1), PL(MIURA, '三浦半島', -1, col='gold', sub='最初の陸揚げ地（忍澤氏）')], routes=[RT(MOTO, MIURA, None, col='gold', t=.3)]),
 CARD('本土での扱いも、', 'この考えを支える。'),
 CALC('船橋市 · 古作貝塚', [['ふたつきの土器2個の中に', '貝輪 51点']]),
 CALC('船橋市 · 古作貝塚', [['ふたつきの土器2個の中に', '貝輪 51点'], ['そのうちオオツタノハ', '9点']]),
 BARS('市原市 · 西広貝塚の貝輪', [{'label': '貝輪の全体', 'value': 400, 'text': '約400点'}, {'label': 'オオツタノハ', 'value': 15, 'text': '15点', 'hi': True}], max=400),
 BARS('市原市 · 西広貝塚の貝輪', [{'label': '貝輪の全体', 'value': 400, 'text': '約400点'}, {'label': 'オオツタノハ', 'value': 15, 'text': '15点 · およそ27点に1点', 'hi': True}], max=400, note='それでも1つの遺跡としては東日本で最多'),
 SHELL('ring', kicker='割れても、つなぎ直して使う（模式図）', labels=[{'text': '穴を開けてつなぎ直す', 'dx': 320, 'dy': -190, 'lx': 230, 'ly': -120, 'hi': 1}]),
 CARD('最高峰の', '威信財。', kicker='忍澤氏', gold=1),
 ROWS('威信財とは', [('持ち主の立場や力を示す', '宝物', True)]),
 CARD('AIの判定は、', 'こうでした。', kicker='最後の候補'),
 THEO('候補 5', [{'k': '候補 5', 'name': '南の島で採り、中継ぎの島で作り、\n手から手へ渡ったリレー'}], hi=[0]),
 GRID(DONE3, new=['4,0', '4,1'], hi=4, total=False),
 GRID(DONE3 + ['4,0', '4,1'], new=['4,2', '4,3'], hi=4, total=False),
 GRID(ALL, hi=4, total_at=.2, rank={0: 4, 1: 4, 2: 3, 3: 2, 4: 1}, kicker='最終結果 · リレー 17点'),
 GRID(ALL, hi=2, kicker='自分で採りに行く縄文人は10点'),
 P('ama', stamp='葛飾北斎「百人一首うばがゑとき」より（江戸時代）', text=T('181km先の荒い岩場', '自分の目では見ていなかった？')),
 # 9 弱点と結論 (251-279)
 CARD('この結論には、', '弱いところがある。', kicker='ただし'),
 weak(1, 0),
 ROWS('忍澤氏自身', [('当時と環境が同じだったとは', '証明できない', True)]),
 MAP(IZU, places=[PL(OSHIMA, '伊豆大島', -1)], regions=[{'at': OSHIMA, 'rx': .3, 'ry': .25, 'label': '昔はいた？', 'col': 'teal', 'ly': -70}], note='その可能性は消せない'),
 weak(2, 1),
 TL_SHIMO(),
 TL_SHIMO([{'y': -5000, 'label': '加曽利 · 北貝塚の2点', 'sub': '縄文時代中期 · それより古い', 'side': -1, 'hi': True}]),
 CARD('誰が作ったのかは、', 'まだ分かっていない。'),
 weak(3, 2),
 ROWS('加曽利貝塚の腕輪そのものの分析', [('どの島の貝か', '報告は見つからず', True)]),
 weak(4, 3),
 ROWS('計算の前提', [('距離', '地図の上の直線'), ('舟の速さ', '別の海での実験の数字', True)]),
 CARD('どちらも', '目安にすぎない。'),
 CARD('今ある記録から', '考える限り。', kicker='条件つきの答え'),
 AI('腕輪の貝は、', '伊豆の島々から来た見込みが高い。'),
 AI('運んだのは1人の冒険者ではなく、', 'いくつもの手。', gold=1),
 P('sb6', stamp=STAMP_UTA, text=T('指先ほどの貝のかけらまで', '捨てずに記録した人々')),
 P('mikura_z13', MIKURA, (15000, 12500), text=T('20年かけて', '島の岩場を歩いた研究者')),
 CARD('約4000年前の', 'ある日。'),
 P('ama', stamp='葛飾北斎「百人一首うばがゑとき」より（江戸時代）', text=T('伊豆の南の島の岩場', '潮がいちばん引く時を待つ')),
 MAP(IZU, places=[PL(MIKURA, '南の島', 1, col='teal'), PL(MOTO, '大島の浜', -1, col='gold')], routes=[RT(MIKURA, MOTO, None, col='teal', t=.3, dur=2.0)], note='舟で北へ · 穴を開けて磨く'),
 MAP(IZU, places=[PL(MOTO, '大島', -1, col='gold'), PL(KASORI, '東京湾の奥のムラ', 1, col='gold')], routes=[RT(MOTO, MIURA, None, col='gold', t=.2), RT(MIURA, KASORI, None, col='cream', t=.9)], note='いくつもの手を渡って'),
 P('kasori_z17', KASORI, (1600, 1300), text=T('東京湾の奥のムラ', 'この貝がすんでいた荒い海を知らない')),
 P('shells_u', stamp='喜多川歌麿（江戸時代）', text=T('貝の腕輪という小さな品物', '産地の記録からたどる')),
 MAP(IZU, places=[PL(MIKURA, '採る', 1, col='teal'), PL(MOTO, '作る', -1, col='gold'), PL(KASORI, '使う', 1, col='gold')],
     routes=[RT(CHAIN[0], CHAIN[1], None, col='teal', t=.2), RT(CHAIN[1], CHAIN[2], None, col='gold', t=.7), RT(CHAIN[2], CHAIN[3], None, col='cream', t=1.2)], note='思っていたよりずっと遠くまでつながっていた'),
 COMMENT('自分で採りに行った？', 'それとも'),
 COMMENT('島の人から手に入れた？', 'あなたはどう思いますか'),
 COMMENT('ぜひコメントで', '教えてください'),
 P('kasori_z17', KASORI, (2000, 1700)),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
ASR = {}

def credit(imgs):
    g = [i for i in imgs if i in GSI_KEYS]; ph = [PHOTO[i] for i in imgs if i in PHOTO]
    return '・'.join((['出典：国土地理院（空中写真）'] if g else []) + ph)
def fit(k, sp):   # a photograph's span (source px across) must not exceed what it has, or the frame shows black bars
    if k not in A or A[k]['z'] is not None: return sp
    return min(sp, int(A[k]['w'] * .98), int(A[k]['h'] * 16 / 9 * .98))
def resolve(s):   # a picture that was not downloaded falls back to its fb (another picture of the same thing, or the words on a card)
    while s.get('layout') == 'photo' and s['img'] not in A:
        fb = s.get('fb') or CARD(*[v for v in [s.get('text', {}).get('title')] if v] or ['']); fb = dict(fb)
        if s.get('text') and fb['layout'] == 'photo' and not fb.get('text'): fb['text'] = s['text']
        s = fb
    if s.get('layout') == 'photo' and s.get('at') is None: s['at'] = ctr(s['img'])
    s.pop('fb', None)
    if s.get('bg') and s['bg']['img'] not in A: s['bg'] = None
    elif s.get('bg') and s['bg'].get('at') is None: s['bg'] = dict(s['bg'], at=ctr(s['bg']['img']))
    return s
for i, (s, l) in enumerate(zip(S, lines)):
    s = S[i] = resolve(dict(s))
    for k in [k for k, v in s.items() if v is None]: s.pop(k)
    if s.get('layout') == 'photo': s['span'] = [fit(s['img'], v) for v in s['span']]
    if s.get('bg'): s['bg'] = dict(s['bg'], span=fit(s['bg']['img'], s['bg']['span']))
    imgs = [i for i in [s.get('img')] + ([s['bg']['img']] if s.get('bg') else []) if i]
    if imgs:
        c = credit(imgs); keep = s.get('source', '')
        s['source'] = (keep + '・' + c) if keep and not keep.startswith('出典：国土地理院') else c
    t = say(l['id'], l['text'])
    if t != l['text']: s['say'] = t
    if l['id'] in ASR: s['asr'] = ASR[l['id']]
# Same picture, next sentence: continue the shot (cont) instead of cutting to an identical frame
ALWAYS = {'timeline', 'bars', 'grid', 'section', 'shell'}
def same_picture(a, b):
    if a['layout'] != b['layout']: return False
    if a['layout'] == 'photo': return a['img'] == b['img']
    if a['layout'] == 'map': return a['view'] == b['view']
    if a['layout'] == 'shell': return a.get('mode') == b.get('mode') and a.get('kicker') == b.get('kicker')
    if a['layout'] in ALWAYS: return a.get('axis') == b.get('axis') and a.get('mode') == b.get('mode') and a.get('kicker', '')[:6] == b.get('kicker', '')[:6]
    if a['layout'] in ('rows', 'calc', 'theories'): return a.get('kicker') == b.get('kicker')
    return False
for a, b in zip(S, S[1:]):
    if same_picture(a, b):
        b['cont'] = True
        if 'bg' in a: b['bg'] = a['bg']
        elif 'bg' in b: b.pop('bg')
        if a.get('source') and not b.get('source'): b['source'] = a['source']
used = sorted({PHOTO[s['img']] for s in S if s.get('img') in PHOTO} | {PHOTO[s['bg']['img']] for s in S if s.get('bg') and s['bg']['img'] in PHOTO})
artists = sorted({re.sub(r'^画像：(.*?)・.*', r'\1', c) for c in used if '・' in c})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '海を越えた貝の腕輪', 'title_en': 'The Shell Bracelet That Crossed the Sea', 'mysteries': ['昔は関東にいた', '南の島から', '自分で採りに', '島の人が作った', '中継ぎの島'], 'chapter_label': 'CHECK',
       'grid': {'rows': ['昔は関東にいた', '南の島から', '自分で採りに', '島の人が作った', '中継ぎの島'], 'cols': ['すみか', '作りかけ', '距離と海', '数と広がり'], 'cw0': 400, 'rs': 34},
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '資料　忍澤成視氏の著作・論文、黒住耐二氏（国立歴史民俗博物館研究報告 2024年）、今橋浩一氏（1980年）、金子浩昌氏（1988年）、橋口尚武氏（1994年）、千葉市立加曽利貝塚博物館、横須賀市自然・人文博物館（2025年）、国立科学博物館、気象庁',
                   '浮世絵　' + '、'.join(artists) + '（メトロポリタン美術館・シカゴ美術館のオープンアクセス、CC0）',
                   '音声　VOICEVOX:青山龍星',
                   '貝・貝輪・地層の図は、資料と台本の数字をもとにした模式図です。距離は地図の上の直線です。点数はAIと制作者がつけた目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
