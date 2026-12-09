#!/usr/bin/env python3
"""Scene assignment for 結城紬 撚らない糸の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(tsumugi is this film's addition: twisted and untwisted yarn, cocoons and floss, drawing thread from the floss, tie-resist,
kasuri marks meeting, the jibata and takahata looms and a magnified weave — all schematics without figures, not photographs;
aizome (chain) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art (Japanese prints of floss-making, weaving and dry-goods shops,
a Meiji print of a silk-reeling machine and of Arkwright, European prints and drawings of spinning, and Stillfried & Co.'s album of 1870s photographs).
Wikimedia Commons refused downloads from this environment. The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon)
YUKI = [36.3055, 139.8765]; OYAMA = [36.3145, 139.8005]; KINU = [36.29, 139.93]; TOKYO = [35.68, 139.77]; EDO = TOKYO
KYOTO = [35.01, 135.77]; OSAKA = [34.69, 135.50]; NARA = [34.685, 135.83]; SENDAI = [38.27, 140.87]; NAGOYA = [35.17, 136.91]; KANAZAWA = [36.56, 136.65]
GSI_KEYS = ('yuki_z16', 'kinu_z15', 'oyama_z16')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kitagawa Utamaro': '喜多川歌麿', 'Utagawa Yoshitora': '歌川芳虎', 'Ryūryūkyo Shinsai': '柳々居辰斎', 'Suzuki Harunobu': '鈴木春信',
      'Torii Kiyonaga': '鳥居清長', 'Utagawa Toyokuni I': '歌川豊国', 'Jules Breton': 'ジュール・ブルトン', 'Jean-François Millet': 'ミレー', 'Karel van Mallery': 'カレル・ファン・マレリ',
      'Raimund von Stillfried': 'シュティルフリート'}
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
JAPAN = {'c': [36.2, 136.6], 'w': 18}; KANTO = {'c': [36.05, 139.85], 'w': 2.6}; KANTO_W = {'c': [36.25, 140.05], 'w': 4.2}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), **kw}
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def BARS(kicker, items, bg=None, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def ROWS(kicker, rows, bg=None, **kw): return {'layout': 'rows', 'kicker': kicker, 'rows': [r if isinstance(r, dict) else {'k': r[0], 'v': r[1] if len(r) > 1 else '', 'hi': len(r) > 2} for r in rows], 'bg': bg, **kw}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'year', 'bg': kw.pop('bg', None), **kw}
def B(img, at=None, span=1500, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def AZ(mode, kicker=None, **kw): return {'layout': 'aizome', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def TS(mode, kicker=None, **kw): return {'layout': 'tsumugi', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name): return CARD('だが、', 'この説にも弱点がある。', kicker=f'説 {n} · {name}')

YR = 1360   # label column right of the yarn
TK = 1240   # label column right of the tsukushi / bucket
def yarn(k='糸（模式図）', **kw): return TS('yarn', k, **kw)
def loose(labels=(), **kw): return yarn(show='loose', labels=list(labels), **kw)
def twist(labels=(), **kw): return yarn(show='twist', labels=list(labels), **kw)
def both(**kw): return yarn('撚った糸と撚らない糸（模式図）', show='both', **kw)
def tsuku(labels=(), **kw): return TS('tsukushi', '糸つむぎ（模式図）', labels=list(labels), **kw)
def mawata(stage, labels=(), k='真綿づくり（模式図）', **kw): return TS('mawata', k, stage=stage, labels=list(labels), **kw)
def kukuri(step, labels=(), **kw): return TS('kukuri', '絣くくり（模式図）', step=step, labels=list(labels), **kw)
def kasuri(phase, labels=(), k='絣のしくみ（模式図）', **kw): return TS('kasuri', k, phase=phase, dx=-210, labels=list(labels), **kw)
def loom(kind, labels=(), **kw): return TS('loom', ('地機' if kind == 'jibata' else '高機') + '（模式図）', loom=kind, labels=list(labels), **kw)
def cloth(**kw): return TS('cloth', '布の拡大（模式図）', la='地機の結城紬', lb='高機で織った紬', **kw)
def rank(**kw): return TS('rank', '1平方メートルあたりの重さ（茨城県の研究機関の比較）', n=7, hi=1, note='絹織物7点を軽い順に並べた順位（数値は省略）', **kw)

PROC = [{'label': '糸つむぎ', 'sub': '2〜3か月', 'col': '#EFE6D2'}, {'label': '絣くくり', 'col': '#F7F2E6'}, {'label': 'たたき染め', 'col': '#5A3E2B'}, {'label': '糊づけ', 'col': '#E8DCC4'}, {'label': '地機で織る', 'sub': '1〜3か月', 'col': '#3B4A6B'}]
def proc(hi=None, **kw): return AZ('chain', '特に時間のかかる工程', steps=PROC, hi=hi, dt=.22, **kw)
PIL3 = [{'k': '1', 'name': '真綿から\n手でつむぐ'}, {'k': '2', 'name': '手くくりの\n絣'}, {'k': '3', 'name': '地機で\n織る'}]
def pillars(hi=None, **kw): return THEO('本場結城紬の技の3つの柱', PIL3, hi=hi, **kw)
TH4 = [{'k': '説 1', 'name': '撚らない\n糸'}, {'k': '説 2', 'name': '農家の\n冬仕事'}, {'k': '説 3', 'name': '腰で張る\n機'}, {'k': '説 4', 'name': '名と\n指定'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
FLOW = [{'label': '冬仕事で\n根づく', 'col': '#EFE6D2'}, {'label': '地機が\n布にする', 'col': '#B9895A'}, {'label': '布が名を\n高める', 'col': '#C8A24E'}, {'label': '名が手仕事\nを守る', 'col': '#3B4A6B'}]
def flow(hi=None, **kw): return AZ('chain', '1本の糸として見ると', steps=FLOW, hi=hi, dt=.3, **kw)
UNESCO = [{'label': '真綿から\n糸をつむぐ', 'col': '#EFE6D2'}, {'label': '糸をくくって\n染める', 'col': '#5A3E2B'}, {'label': '腰で張る機\nで織る', 'col': '#3B4A6B'}]
def unesco(hi=None, **kw): return AZ('chain', 'ユネスコの代表一覧に記された技', steps=UNESCO, hi=hi, dt=.3, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
KEICHO = {'from': 1596, 'to': 1615, 'label': '慶長年間', 'hi': True}
E1600 = ev(1600, '関ヶ原の戦い', '1600年', -1); E1770 = ev(1770, '糸を紡ぐ機械（イギリス）', '18世紀', 1)
def ktl(ev=(), spans=(KEICHO,), **kw): return TL('結城紬の歩み', [1550, 2050], 50, list(ev), spans=list(spans), **kw)
E1956 = ev(1956, '重要無形文化財に指定', '1956年', 1); E1977 = ev(1977, '伝統的工芸品に指定', '1977年', -1); E2010 = ev(2010, 'ユネスコ無形文化遺産', '2010年', 1)
def mtl(ev=(), **kw): return TL('結城紬の歩み', [1940, 2020], 10, list(ev), **kw)
def hist(spans=(), **kw): return TL('絹と紬の歩み', [700, 2050], 100, [{'y': 750, 'label': '常陸の国の絹', 'sub': '奈良時代（語り伝え）', 'side': 1}], spans=[KEICHO] + list(spans), **kw)
INSP = BARS('反物の検査の数（茨城県の研究機関の報告）', [], max=33000)
def insp(n, hi=()): return BARS('反物の検査の数（茨城県の研究機関の報告）', [dict(p, hi=i in hi) for i, p in enumerate([{'label': '1980年度', 'value': 31288, 'text': '3万1288反'}, {'label': '2009年度', 'value': 3737, 'text': '3737反'}][:n])], max=33000)
BG_Y = B('yuki_z16', [36.3015, 139.884], 2600); BG_KINU = B('kinu_z15', KINU, 6000)
ST_ALBUM = '1870年代の写真'
ST_FLOSS = '歌麿 · 真綿をのばす · 1790年ごろ'; ST_WEAVE1 = '歌麿 · 機を織る女 · 1796年ごろ'; ST_WEAVE2 = '歌麿 · 機織り · 1800年ごろ'
ST_FACTORY = '北斎 · 機織り（摺物）· 1802年ごろ'; ST_NURI = '春信「塗桶の暮雪」· 1766年ごろ'; ST_NURI2 = '春信 · 真綿と塗桶 · 18世紀後半'
ST_REEL = '芳虎 · 築地の製糸機械 · 1872年'; ST_ARK = '泰西偉人伝 アークライト · 1870年ごろ'; ST_MITSUI = '北斎 · 駿河町三井見世 · 1830年ごろ'
ST_ECHIGO = '清長 · 越後屋の前 · 1789年ごろ'; ST_YOGI = '夜着（着物形の掛け布団）· 20世紀初め'; ST_KOSODE = '小袖 · 18〜19世紀'
ST_BRETON = 'ブルトン「糸車の女」· 1884年'; ST_MILLET = 'ミレー「糸を紡ぐ女」· 1853年'; ST_VMREEL = '「絹の巻き取り」· 1595年ごろ'; ST_SPIN = '辰斎 · 糸車（摺物）· 19世紀'
BG_KIMONO = B('kimono_x', None, 720, .35)

S = [
 # はじめに (1-22)
 P('floss', [800, 900, 0], (1400, 1250), stamp=ST_FLOSS, text=T('機械の時代に', '指先だけで糸を引く')),
 P('arkwright', [860, 1350, 0], (1600, 1350), stamp=ST_ARK, text=T('18世紀のイギリス', '糸を紡ぐ機械が生まれる')),
 P('reeling', span=(2350, 2000), stamp=ST_REEL, text=T('工場の機械が', '同じ太さの糸を休みなく')),
 CARD('速く、安く、', 'むらがない。'),
 twist(twisting=1, labels=[LB('糸を人の手で作る理由は', YR, 520), LB('もう残っていない？', YR, 590, hi=1)]),
 P('millet', [850, 1500, 0], (1650, 1400), stamp=ST_MILLET, text=T('糸を紡ぐ仕事は', 'ずっと人の手のもの')),
 TL('糸づくりの歩み', [1000, 2050], 100, [hi_(E1770)], spans=[{'from': 1000, 'to': 1770, 'label': '人の手で紡ぐ時代'}]),
 MAP(KANTO, places=[PL(YUKI, '茨城県 結城市', 1, col='gold'), PL(OYAMA, '栃木県 小山市', -1, col='gold'), PL(TOKYO, '東京', -1)], note='今も人の指で糸を引き出す'),
 mawata('spread', [LB('真綿', YR, 500, '繭を広げて作る', hi=1, s=48)]),
 loose([LB('撚りをかけない', YR, 520, hi=1, s=48)]),
 twist(twisting=1, labels=[LB('普通の糸は', YR, 500), LB('ねじり合わせて強くする', YR, 570, hi=1)]),
 loose([LB('撚らない糸は弱く', YR, 500), LB('すぐに毛羽立つ', YR, 570, hi=1)], fuzz=1),
 P('weave1', [900, 1250, 0], (1500, 1300), stamp=ST_WEAVE1, text=T('わざわざ', '弱い糸で織り続けた')),
 P('yuki_z16', [36.3015, 139.884], (2400, 1900), text=T('その布の名は', '結城紬')),
 CARD('2010年', 'ユネスコの無形文化遺産に', kicker='その技が登録された', gold=0),
 CARD('世界が守るべき', '技の1つに。'),
 P('breton', [870, 1500, 0], (1600, 1400), stamp=ST_BRETON, text=T('手で紡ぐのが', '当たり前だった時代')),
 CARD('機械が来たあとも、', '手を離さなかった。', gold=1),
 tsuku(labels=[LB('手つむぎの糸は', TK, 300), LB('なぜ機械の時代を', TK, 370, hi=1), LB('生き延びたのか', TK, 430, hi=1)]),
 P('kinu_z15', KINU, (6500, 5200), text=T('結城紬', '手つむぎの糸の謎')),
 P('kinu_z15', KINU, (6000, 4800), text=T('結城紬', '手つむぎの糸の謎')),
 CARD('気に入っていただけたら、', 'チャンネル登録をお願いします。', bg=BG_KINU),
 # 01 撚らない糸 (23-51)
 CH('01', '撚らない糸', '結城紬とは', B('floss', [800, 900, 0], 1600, .3)),
 AZ('chain', '紬ができるまで', steps=[{'label': '繭', 'col': '#F1E9D6'}, {'label': '真綿', 'col': '#EFE6D2'}, {'label': '引き出した\n糸', 'col': '#E8DCC4'}, {'label': '絹織物', 'col': '#3B4A6B'}], dt=.3),
 P('vmreel', span=(2300, 1800), stamp=ST_VMREEL, text=T('生糸は', '繭から長い1本の糸を繰る')),
 mawata('spread', [LB('繭を綿のような塊に', YR, 470), LB('そこから糸を作り直す', YR, 540, hi=1)]),
 P('kosode', [800, 1400, 0], (1400, 1250), stamp=ST_KOSODE, text=T('生糸で織った布', 'なめらかな艶')),
 loose([LB('紬の糸には', YR, 500), LB('小さな節やふくらみ', YR, 570, hi=1)], slub=1),
 CARD('その素朴な表情が、', '紬らしさ。', bg=BG_KIMONO, gold=1),
 mawata('boil', [LB('繭を煮て', 1420, 560), LB('柔らかくする', 1420, 630, hi=1)]),
 P('floss', [800, 1000, 0], (1300, 1150), stamp=ST_FLOSS, text=T('ぬるま湯の中で', '押し広げて乾かす')),
 mawata('cloud', [LB('空気をたっぷり含む', YR, 470), LB('雲のような手ざわり', YR, 540, hi=1)], air=1),
 P('yogi', [900, 1300, 0], (1700, 1500), stamp=ST_YOGI, text=T('真綿は', '布団や防寒の中綿にも')),
 CARD('軽いのに、', '暖かい。', gold=1),
 mawata('cocoon', [LB('生糸を取るのに向かない繭', 960, 780, al='center')], k='繭（模式図）'),
 mawata('cocoon', [LB('形の崩れた繭や、中が空の繭', 960, 780, al='center', hi=1)], k='繭（模式図）', bad=1),
 AZ('chain', '使い道の乏しい繭が', steps=[{'label': '使い道の\n乏しい繭', 'col': '#CDBF9F'}, {'label': '真綿', 'col': '#EFE6D2'}, {'label': '上等な\n着物の糸', 'col': '#C8A24E'}], hi=2, dt=.35),
 tsuku(dur=1.2, labels=[LB('つくし', TK, 300, '真綿を巻き付ける道具', hi=1, s=48)]),
 tsuku(wet=1, labels=[LB('指で繊維を引き出し', TK, 300), LB('唾液で湿らせてまとめる', TK, 370, hi=1)]),
 loose([LB('ねじりは加えない', YR, 520, hi=1, s=48)]),
 loose([LB('繊維は指先で', YR, 500), LB('軽くまとめられているだけ', YR, 570, hi=1)]),
 loose([LB('空気を含んだまま', YR, 500), LB('布になる', YR, 570, hi=1)], air=1),
 ROWS('研究機関の説明', [('栃木県', '軽くて暖かく、柔らかな独特の風合い', 1)]),
 ROWS('研究機関の説明', [('栃木県', '軽くて暖かく、柔らかな独特の風合い'), ('茨城県', '昔から軽くて暖かく、着心地がよい', 1)]),
 pillars(),
 pillars(hi=[0]),
 pillars(hi=[1]),
 pillars(hi=[2]),
 mtl([hi_(E1956)]),
 P('reeling', span=(2350, 2000), stamp=ST_REEL, text=T('1956年', '糸作りはとうに機械の時代')),
 CARD('これほど手間のかかるやり方が、', 'なぜ守られてきたのか。', fs=64),
 # 02 慶長の名 (52-77)
 CH('02', '慶長の名', '結城紬の歩み', B('echigoya', None, 2000, .3)),
 hist(),
 MAP(KANTO_W, regions=[{'at': [36.38, 140.32], 'rx': .55, 'ry': .45, 'label': '常陸の国', 'col': 'gold'}], places=[PL(YUKI, '結城', -1, col='cream')], note='今の茨城県の大部分にあたる土地'),
 P('weave2', [900, 1000, 0], (1500, 1300), stamp=ST_WEAVE2, text=T('産地で語り継がれた', '古くから絹を織る土地')),
 CARD('ただし、', 'ここは慎重に。'),
 hist(spans=[{'from': 800, 'to': 1590, 'label': '1本の線で結ぶ確かな記録は？'}]),
 CARD('正倉院の品と', '直接つながる資料は見当たらない', kicker='確かめられないこと', fs=64),
 CARD('「1300年」', kicker='よく見る言い方', sub='その数字の裏づけは確かめられない', fs=110),
 ROWS('文化庁 文化遺産データベースの解説', [('名の始まり', 'もっと手堅い手がかり')]),
 ktl(),
 ktl(note='慶長は1596年から1615年までの年号'),
 P('factory', [1300, 900, 0], (2200, 1550), stamp=ST_FACTORY, text=T('江戸時代の初め', 'すでに相当な量が')),
 ROWS('名前の移り変わり（文化庁の解説）', [('常陸紬', 'それより前の呼び名'), ('結城紬', '慶長年間から', 1)]),
 CARD('紬はもともと', 'どんな布だったのか。', fs=64),
 P('st_farm', span=(2300, 1900), stamp=ST_ALBUM, text=T('繭のとれる土地で', '家族が着るための布')),
 P('st_farm', span=(2100, 1800), stamp=ST_ALBUM, text=T('繭のとれる土地で', '売るための品ではなかった')),
 MAP(JAPAN, places=[PL(YUKI, '結城', 1, col='gold')], note='土地の名を背負った特産品へ'),
 ROWS('伝えられていること（江戸時代の初め）', [('この地の代官', '他の産地の技を取り入れ、改良を進めた', 1)]),
 ktl(spans=[KEICHO, {'from': 1615, 'to': 2026, 'label': '400年以上'}]),
 ktl([hi_(E1600)]),
 CARD('徳川の世が始まるころ、', '結城の布は名前を持っていた。', fs=64, bg=B('mitsui', None, 2200, .3)),
 P('mitsui', [1300, 1250, 0], (2000, 1500), stamp=ST_MITSUI, text=T('名前が定まれば', 'その名で売り買いされる')),
 MAP(JAPAN, places=[PL(YUKI, '結城', 1, col='gold')], routes=[RT(YUKI, p, None, col='gold', dashed=1, t=.2 + i * .18, wd=3) for i, p in enumerate([EDO, KYOTO, OSAKA, NAGOYA])], note='遠くの町の人々も、結城の名を頼りに'),
 CARD('ピラミッドの時代のような', '古さはない。'),
 ktl([hi_(E1770)], spans=[KEICHO, {'from': 1770, 'to': 2026, 'label': '機械の時代'}]),
 CARD('結城の糸だけが、', '手の中に残った。', gold=1, bg=B('nurioke', [700, 1500, 0], 1500, .3)),
 # 03 30を超える工程 (78-110)
 CH('03', '30を超える工程', '1反ができるまで', B('weave1', [900, 1250, 0], 1600, .3)),
 CARD('30以上', kicker='工程の数', sub='40以上と数える資料もある', fs=140, gold=0),
 proc(),
 proc(hi=[0]),
 CARD('2か月から3か月', kicker='1反ぶんの糸をつむぐのに', sub='栃木県産業技術センターの資料', fs=110, gold=0, bg=B('nurioke', [700, 1500, 0], 1500, .3)),
 CARD('一人前になるまで、', '数年。'),
 tsuku(uneven=1, labels=[LB('力が少し強ければ', TK, 300), LB('糸は太くなる', TK, 370, hi=1)]),
 tsuku(brk=1, labels=[LB('弱ければ', TK, 300), LB('途中で切れる', TK, 370, hi=1)]),
 P('nurioke', [750, 1450, 0], (1400, 1250), stamp=ST_NURI, text=T('その加減を', '来る日も来る日も')),
 proc(hi=[1]),
 kukuri('tie', [LB('墨で印を付け', YR, 760), LB('木綿の糸で固くくくる', YR, 830, hi=1)]),
 kukuri('tie', [LB('染めるときにはほどけず', YR, 760), LB('染めたあとはすぐほどける', YR, 830, hi=1)]),
 kasuri('woven', [LB('亀甲絣のような', 1330, 480), LB('細かい柄では', 1330, 550), LB('くくりがおびただしい数に', 1330, 620, hi=1)], k='細かい絣の柄（模式図）', dur=1.2),
 kasuri('warp', [LB('糸をあらかじめ', 1330, 480), LB('染め分けておく', 1330, 550, hi=1)]),
 kasuri('woven', [LB('たて糸とよこ糸の点が', 1330, 480), LB('ぴたりと重なって柄に', 1330, 550, hi=1)]),
 kasuri('woven', [LB('わずかなずれも', 1330, 480), LB('柄の乱れとして残る', 1330, 550, hi=1)], shift=1, dur=1.2),
 proc(hi=[2]),
 TS('tataki', 'たたき染め（模式図）', dye='#5A3E2B', labels=[LB('束を棒の先に付け', 1240, 380), LB('床に打ちつけて染める', 1240, 450, hi=1)]),
 kukuri('dye', [LB('狭いすき間まで', YR, 760), LB('むらなく色を入れる', YR, 830, hi=1)], dye='#5A3E2B'),
 proc(hi=[3]),
 loose([LB('小麦粉の糊で', YR, 500), LB('糸を補強する', YR, 570, hi=1)], fuzz=1, coat=1),
 loose([LB('毛羽立ちを抑え', YR, 500), LB('機にかけても切れない', YR, 570, hi=1)], fuzz=1, coat=1),
 loose([LB('織り上げたあと', YR, 500), LB('湯で洗い落とす', YR, 570, hi=1)], fuzz=1, coat=1, wash=1),
 loose([LB('ふっくらと空気を含み', YR, 500), LB('柔らかさを取り戻す', YR, 570, hi=1)], air=1),
 proc(hi=[4]),
 CARD('1か月から3か月', kicker='地機で織り上げるのに', sub='柄による', fs=110, gold=0, bg=B('weave1', [900, 1250, 0], 1500, .3)),
 CARD('1年以上', kicker='複雑な柄では', fs=140, gold=0),
 BARS('1反にかかる時間（資料による目安）', [{'label': '糸つむぎ', 'value': 3, 'text': '2〜3か月'}, {'label': '機織り', 'value': 3, 'text': '1〜3か月'}, {'label': '複雑な柄の機織り', 'value': 12, 'text': '1年以上', 'hi': True}], max=13),
 proc(hi=[0, 1, 2, 3, 4], note='どれか1つが欠けても、あの布にはならない'),
 kasuri('woven', [LB('糸の太さが', 1330, 480), LB('そろわなければ', 1330, 550), LB('柄は合わない', 1330, 620, hi=1)], shift=1, dur=1),
 CARD('くくりが甘ければ、', '柄はにじむ。'),
 loose([LB('糊が足りなければ', YR, 500), LB('機の上で切れる', YR, 570, hi=1)], fuzz=1, brk=1),
 CARD('これほどの手順を、', '1人が一代で思いつけるだろうか。', fs=64),
 # 04 顕微鏡の目 (111-134)
 CH('04', '顕微鏡の目', '研究機関の調べ', B('weave2', [900, 1000, 0], 1600, .3)),
 ROWS('研究機関の調べ', [('1980年代', '茨城県の研究機関が布の性質を測る', 1)]),
 CARD('手つむぎの糸の質は、', '布にどう表れるか。', kicker='試験機で確かめる', fs=64),
 CARD('軽さと暖かさを、', '数字で。', kicker='茨城県の研究機関'),
 rank(),
 rank(labels=[LB('昔からの評判は、測定でも裏づけられた', 960, 300, al='center', s=36, hi=1)]),
 P('weave2', [900, 1100, 0], (1500, 1300), stamp=ST_WEAVE2, text=T('暖かさの理由は', '織機の仕組み？')),
 loom('takahata'),
 loom('jibata', hi='lower'),
 cloth(),
 cloth(labels=[LB('地機の布は凹凸が大きく、よこ糸が詰まる', 960, 300, al='center', s=34, hi=1)]),
 cloth(wind=1, labels=[LB('風を通しにくく、熱を逃がしにくい', 960, 300, al='center', s=34, hi=1)]),
 cloth(wind=1, labels=[LB('着たときの暖かさにつながる（推察）', 960, 300, al='center', s=34, hi=1)]),
 ROWS('栃木県の研究機関の報告', [('唾液の代わりに', '薄い糊を使う試み')]),
 tsuku(wet=1, labels=[LB('唾液の代わりに', TK, 300), LB('薄い糊を使う', TK, 370, hi=1)]),
 ROWS('栃木県の研究機関の報告', [('唾液の代わりに', '薄い糊を使う試み'), ('結果', '同じくらいの作業のしやすさと糸の質', 1)]),
 P('nurioke', [750, 1450, 0], (1500, 1300), stamp=ST_NURI, text=T('昔ながらの手仕事を', '今の暮らしに合わせて')),
 CARD('調査は、', 'まだ途中にある。'),
 loose([LB('軽さと暖かさは', YR, 500), LB('撚らない糸から？', YR, 570, hi=1)], air=1),
 loom('jibata', labels=[LB('それとも', 300, 330), LB('地機の織り方から？', 300, 400, hi=1)]),
 CARD('糸か、織り方か。', 'その割合はわかっていない。'),
 CARD('ここから', '1つの大きな問いが立ち上がる。', fs=64),
 P('yuki_z16', [36.3015, 139.884], (2200, 1800), text=T('機械の時代に', 'なぜ手つむぎを残したのか')),
 th4(),
 # 05 空気を抱く糸 (135-157)
 CH('05', '空気を抱く糸', '説 1', B('nurioke2', [700, 1500, 0], 1500, .3)),
 both(),
 both(twisting=1, air=1, hi='twist'),
 both(air=1, hi='loose'),
 CARD('無撚糸', kicker='茨城県の研究機関の呼び方', sub='撚りのない糸', fs=140, gold=0),
 loose([LB('強く引っぱると', YR, 500), LB('切れやすい', YR, 570, hi=1)], brk=1),
 loose([LB('強度が弱く', YR, 500), LB('毛羽立ちやすい', YR, 570, hi=1)], fuzz=1),
 tsuku(labels=[LB('指先で加減して引くから', TK, 300), LB('細く長く続けられる', TK, 370, hi=1)]),
 CARD('手でつむぐことは、', 'ほとんど唯一の方法だった。', gold=1, fs=64),
 twist(twisting=1, labels=[LB('機械で紡ぐときは', YR, 500), LB('撚りをかけてからませる', YR, 570, hi=1)]),
 loose([LB('結城の糸は', YR, 500), LB('その前提の外にある', YR, 570, hi=1)]),
 CARD('機械の得意な形に、', 'そもそも乗らない糸。'),
 P('nurioke2', [720, 1300, 0], (1550, 1400), stamp=ST_NURI2, text=T('情景を', '思い浮かべてみたい')),
 P('nurioke2', [720, 1500, 0], (1400, 1250), stamp=ST_NURI2, text=T('冬の座敷で', '膝の脇につくしを')),
 tsuku(wet=1, labels=[LB('左手で真綿を引き', TK, 300), LB('指先で糸を湿らせる', TK, 370, hi=1)]),
 tsuku(labels=[LB('膝元の桶に', TK, 300), LB('音もなく溜まっていく', TK, 370, hi=1)]),
 P('st_village', span=(2300, 1850), stamp=ST_ALBUM, text=T('外では北風', '部屋には指の動きだけ')),
 WEAK(1, '空気を抱く糸'),
 ROWS('結城の周りで作られてきた紬', [('撚りをかけた糸の紬', ''), ('機械で織った紬', '')]),
 P('st_women', span=(2000, 1650), stamp=ST_ALBUM, text=T('それらも紬として', '人々に着られてきた')),
 CARD('撚らない糸でなければ、', 'とまでは言い切れない。'),
 cloth(wind=1, labels=[LB('暖かさの理由の1つは地機の織り方？', 960, 300, al='center', s=34, hi=1)]),
 CARD('糸だけで説明しきれるか。', '決め手はまだない。'),
 # 06 農家の冬仕事 (158-186)
 CH('06', '農家の冬仕事', '説 2', B('st_farm', None, 2200, .3)),
 P('kinu_z15', KINU, (6500, 5200), text=T('鬼怒川に沿った一帯', '古くから養蚕が盛ん')),
 P('kinu_z15', KINU, (5500, 4400), text=T('ユネスコの解説', '桑と蚕に向いた土地')),
 P('st_farm', span=(2300, 1900), stamp=ST_ALBUM, text=T('農作業の手が空く季節', '副業として作られた')),
 mawata('cocoon', [LB('生糸にならない繭は', 960, 780, al='center'), LB('売り物になりにくい', 960, 850, al='center', hi=1)], k='繭（模式図）', bad=1),
 mawata('spread', [LB('真綿にすれば', YR, 470), LB('家の中で糸に変えられる', YR, 540, hi=1)]),
 P('nurioke2', [720, 1400, 0], (1500, 1350), stamp=ST_NURI2, text=T('冬の夜にも', '少しずつ進められる')),
 P('reeling', span=(2350, 2000), stamp=ST_REEL, text=T('大きな機械も', '元手もいらない')),
 tsuku(labels=[LB('必要なのは', TK, 300), LB('真綿とつくし', TK, 370, hi=1), LB('そして指先だけ', TK, 430, hi=1)]),
 P('st_women', span=(2000, 1650), stamp=ST_ALBUM, text=T('母から娘へ', '手渡された糸つむぎ')),
 P('nurioke', [800, 1600, 0], (1500, 1300), stamp=ST_NURI, text=T('囲炉裏のそばで', '母の指を見つめる')),
 P('nurioke', [800, 1600, 0], (1300, 1150), stamp=ST_NURI, text=T('やがて自分も', '真綿に手を伸ばす')),
 tsuku(uneven=1, labels=[LB('最初の糸は', TK, 300), LB('むらだらけ', TK, 370, hi=1)]),
 tsuku(labels=[LB('何年か経つと', TK, 300), LB('母と同じ細さの糸に', TK, 370, hi=1)]),
 P('floss', [800, 1100, 0], (1400, 1250), stamp=ST_FLOSS, text=T('特別な技というより', '日々の手仕事の1つ')),
 P('reeling', span=(2200, 1900), stamp=ST_REEL, text=T('工場が建っても', '家の仕事は家の中に')),
 CARD('工場と競う産業ではなく、', '暮らしの一部だった。', gold=1, fs=64),
 CARD('工場と競う産業ではなく、', '暮らしの一部だった。', gold=1, fs=64),
 WEAK(2, '農家の冬仕事'),
 P('st_village', span=(2300, 1850), stamp=ST_ALBUM, text=T('繭のとれる土地で', '家で着るために広く')),
 CARD('養蚕と冬の副業は、', '日本の多くの村にあった。', bg=B('st_village', None, 2200, .3)),
 MAP(JAPAN, places=[PL(YUKI, '結城', 1, col='gold')], note='多くの土地で姿を消し、結城では残った'),
 CARD('それだけでは、', 'その差を説明できない。'),
 CARD('ここで少し、', '外からの目に。', bg=BG_Y),
 CARD('1枚の布ではなかった', kicker='2010年 · ユネスコの代表一覧に記されたのは', fs=80),
 unesco(),
 unesco(hi=[0, 1, 2], note='一連の技が記された'),
 ROWS('ユネスコの解説', [('保持会の人々', '若い織り手を育て、実演を続ける', 1)]),
 P('weave1', [900, 1350, 0], (1450, 1250), stamp=ST_WEAVE1, text=T('世界が目を留めたのは', '作り続ける人の手')),
 # 07 腰で張る機 (187-212)
 CH('07', '腰で張る機', '説 3', B('factory', [1300, 900, 0], 2200, .3)),
 loom('jibata', labels=[LB('地機', 300, 330, '日本で最も古い形の織機とされる', s=48, hi=1)]),
 loom('jibata', hi='waist', tension=1, labels=[LB('体を前後させて', 300, 330), LB('糸の張りを加減する', 300, 400, hi=1)]),
 ROWS('文化庁の解説', [('地機', 'たて糸を腰で吊って張りを調整する古い形の機', 1)]),
 loose([LB('撚りのない糸は', YR, 500), LB('切れやすい', YR, 570, hi=1)], brk=1),
 loom('takahata', labels=[LB('一定の力で張り続けると', 300, 330), LB('負担がかかりすぎる？', 300, 400, hi=1)]),
 loom('jibata', hi='waist', tension=1, labels=[LB('人の腰なら', 300, 330), LB('張りをゆるめたり強めたり', 300, 400, hi=1)]),
 CARD('弱い糸だからこそ、', '人の体で張る機が要る。', gold=1),
 CARD('この機があるからこそ、', '弱い糸でも布になる。', gold=1),
 P('weave1', [900, 1350, 0], (1500, 1300), stamp=ST_WEAVE1, text=T('座る位置が低く', '体が機の一部になる')),
 P('weave1', [900, 1500, 0], (1350, 1200), stamp=ST_WEAVE1, text=T('長く織り続ければ', '腰や背中に負担も')),
 P('yuki_z16', [36.3015, 139.884], (2000, 1600), text=T('それでもこの機は', '結城で選ばれ続けた')),
 P('factory', [1300, 900, 0], (2300, 1600), stamp=ST_FACTORY, text=T('情景は', 'こうだ')),
 P('factory', [1250, 950, 0], (1900, 1350), stamp=ST_FACTORY, text=T('板の間で', '低い腰掛けに座る')),
 loom('jibata', hi='waist', labels=[LB('腰に幅の広い帯', 300, 330), LB('たて糸がまっすぐ前へ', 300, 400, hi=1)]),
 loom('jibata', hi='waist', tension=1, shuttle=1, labels=[LB('杼でよこ糸を通すたびに', 300, 330), LB('体をわずかに反らせる', 300, 400, hi=1)]),
 P('weave1', [900, 1250, 0], (1600, 1400), stamp=ST_WEAVE1, text=T('打ち込みの音と', '息づかい')),
 cloth(wind=1, labels=[LB('地機の織り方は目の詰まった暖かい布に', 960, 300, al='center', s=34, hi=1)]),
 AZ('chain', '糸と機', steps=[{'label': '撚らない\n糸', 'col': '#EFE6D2'}, {'label': '地機', 'col': '#B9895A'}, {'label': '結城紬の\n手ざわり', 'col': '#C8A24E'}], hi=2, dt=.35),
 AZ('chain', '糸と機', steps=[{'label': '撚らない\n糸', 'col': '#EFE6D2'}, {'label': '地機', 'col': '#B9895A'}, {'label': '結城紬の\n手ざわり', 'col': '#C8A24E'}], hi=[0, 1, 2], note='片方だけを機械に替えることはできなかった？'),
 WEAK(3, '腰で張る機'),
 loom('takahata', labels=[LB('多くの産地は', 300, 330), LB('高機や動力の機へ', 300, 400, hi=1)]),
 ROWS('結城の周りで作られてきた紬', [('撚りをかけた糸の紬', ''), ('機械で織った紬', '今も作られている', 1)]),
 CARD('地機でなければ', '紬が織れないわけではない。'),
 CARD('なぜ、わざわざ', '地機を残したのか。'),
 CARD('その問いは、', 'はじめに戻ってしまう。'),
 # 08 名と指定が守った技 (213-258)
 CH('08', '名と指定が守った技', '説 4', B('mitsui', [1300, 1250, 0], 2200, .3)),
 P('echigoya', [820, 1600, 0], (1500, 1300), stamp=ST_ECHIGO, text=T('慶長年間から', '上等な紬の代名詞に')),
 CARD('名前に値打ちがあれば、', '作り方を守ろうとする力が働く。', fs=64),
 CARD('安く早い方法に替えれば、', '名前の値打ちが下がる。', fs=64),
 mtl([hi_(E1956)]),
 pillars(hi=[0, 1, 2]),
 pillars(hi=[0, 1, 2], note='3つがそろって初めて本場の技'),
 ROWS('技を守る保持団体', [('本場結城紬技術保持会', '', 1)]),
 mtl([E1956, hi_(E1977)]),
 CARD('手仕事を続ける理由を、', '外からはっきりと与えた。', fs=64),
 CARD('機械を使えば、', '早くできる。'),
 CARD('だが、それでは', '本場とは名乗れない。', gold=1),
 CARD('手つむぎの糸に、', '替えられない値打ちが生まれた。', fs=64),
 P('mitsui', [1300, 1250, 0], (2000, 1500), stamp=ST_MITSUI, text=T('呉服店で', '反物の証紙を確かめる')),
 P('echigoya', [820, 1500, 0], (1450, 1250), stamp=ST_ECHIGO, text=T('小さな紙の向こうに', '何か月もの指の仕事')),
 CARD('証紙', kicker='産地と作り方を示す小さな印', fs=140, gold=0),
 CARD('手つむぎかどうかは、', '見た目だけでは分からない。'),
 CARD('だからこそ、その印が', '信用の支えに。', gold=1),
 WEAK(4, '名と指定'),
 ktl([E1770, hi_(E1956)], spans=[KEICHO, {'from': 1770, 'to': 2026, 'label': '機械の時代'}]),
 CARD('指定より前に消えていれば、', '守るものは何も残らなかった。', fs=64),
 CARD('制度が守ったのは、', 'すでに生き残っていた技。', gold=1),
 CARD('なぜ指定の時まで残ったのか。', 'その問いには答えていない。', fs=64),
 BARS('反物の検査の数（茨城県の研究機関の報告）', [{'label': '1980年度', 'value': 31288, 'text': '3万1288反'}, {'label': '2009年度', 'value': 3737, 'text': '3737反'}], max=33000, note='指定のあとも生産は減り続けた'),
 insp(1, hi=(0,)),
 insp(2, hi=(1,)),
 CARD('制度は技を守れても、', '着る人を増やすことまではできない。', fs=60),
 th4(),
 th4(hi=[0]),
 th4(hi=[1]),
 th4(hi=[2]),
 th4(hi=[3]),
 flow(),
 flow([0]),
 flow([1]),
 flow([2, 3]),
 flow([0, 1, 2, 3], note='4つの説は1本の糸のようにつながる'),
 P('nurioke2', [720, 1400, 0], (1500, 1350), stamp=ST_NURI2, text=T('最後に残るのは', '糸を引き続けた人々')),
 CARD('だが、それを確かめる', '記録は多くない。'),
 CARD('家の中の仕事は、', '帳面に残りにくい。'),
 CARD('なぜ機械の時代にも、', '手つむぎを続けたのか。'),
 CARD('はっきりした決着は、', 'ついていない。'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全て。'),
 CARD('答えが出ていないこと自体が、', 'この謎の奥行き。', fs=64),
 tsuku(labels=[LB('指先の感覚は', TK, 300), LB('数字には残りきらない', TK, 370, hi=1)]),
 # 09 今も続く糸つむぎ (259-294)
 CH('09', '今も続く糸つむぎ', '結城紬のいま', BG_Y),
 MAP(KANTO, places=[PL(YUKI, '結城市', 1, col='gold'), PL(OYAMA, '小山市', -1, col='gold')], note='糸つむぎ・絣くくり・地機の織りを受け継ぐ'),
 P('oyama_z16', OYAMA, (2600, 2000), text=T('栃木県の支援センター', '後継者を育てる事業')),
 ROWS('紬を調べ続ける研究機関', [('茨城県', '紬のための部門'), ('栃木県', '紬のための部門')]),
 CARD('ただし、', '道のりは平らではない。'),
 BARS('生産反数（ある報告による）', [{'label': 'ピーク', 'value': 20, 'text': '1'}, {'label': '減ったあと', 'value': 1, 'text': '20ぶんの1', 'hi': True}], max=20),
 CARD('糸をつむぐ人が減り、', '糸そのものが足りない。'),
 loose([LB('反物に使えない糸を', YR, 500), LB('引きそろえて生かす研究', YR, 570, hi=1)], slub=1),
 P('st_women', span=(2000, 1650), stamp=ST_ALBUM, text=T('着る人が減り', '糸を引く指も減った')),
 tsuku(labels=[LB('それでも', TK, 300), LB('真綿を引く手は止まらない', TK, 370, hi=1)]),
 P('nurioke', [750, 1450, 0], (1500, 1300), stamp=ST_NURI, text=T('道具も', '大きくは変わっていない')),
 tsuku(wet=1, labels=[LB('つくしに真綿を巻き', TK, 300), LB('指先で引き 唾液でまとめる', TK, 370, hi=1)]),
 unesco(hi=[0, 1, 2]),
 ktl(spans=[KEICHO, {'from': 1615, 'to': 2026, 'label': '骨格は大きくは変わっていない'}]),
 P('reeling', span=(2350, 2000), stamp=ST_REEL, text=T('機械は', 'もっと速く糸を作れる')),
 P('floss', [800, 900, 0], (1400, 1250), stamp=ST_FLOSS, text=T('それでも', '指先でしか作れない糸を')),
 P('mitsui', [1300, 1250, 0], (2100, 1550), stamp=ST_MITSUI, text=T('呉服店で見かける機会は', 'もう多くないかもしれない')),
 P('yogi', [900, 1300, 0], (1700, 1500), stamp=ST_YOGI, text=T('真綿の入った布団や', '箪笥の紬の着物')),
 P('nurioke2', [720, 1400, 0], (1500, 1350), stamp=ST_NURI2, text=T('真綿の布団に', 'くるまった冬の夜')),
 CARD('華やかな晴れ着より、', '上等な普段着として。', bg=BG_KIMONO),
 AZ('chain', 'あの柔らかさの奥に', steps=[{'label': '繭を\n煮る', 'col': '#F1E9D6'}, {'label': '広げて\n真綿に', 'col': '#EFE6D2'}, {'label': '指先で\n糸を引く', 'col': '#C8A24E'}], hi=[0, 1, 2], dt=.35),
 P('yuki_z16', [36.3015, 139.884], (2400, 1900), text=T('すごいと', '声高に言う必要はない')),
 CARD('1反の糸に2か月から3か月。', 'その仕事が今も続いている。', fs=64),
 P('kinu_z15', KINU, (6000, 4800), text=T('その事実だけで', 'ものづくりの厚みは伝わる')),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0]),
 th4('あなたはどの説？', hi=[1]),
 th4('あなたはどの説？', hi=[2]),
 th4('あなたはどの説？', hi=[3]),
 COMMENT('あなたのお考えを', 'コメント欄でお聞かせください'),
 COMMENT('結城紬や真綿の思い出を', 'ぜひ書き込んでいただけると嬉しいです'),
 P('weave2', [900, 1100, 0], (1500, 1300), stamp=ST_WEAVE2, text=T('紬に触れる機会があったら', '指先でそっと')),
 P('weave2', [900, 1300, 0], (1300, 1150), stamp=ST_WEAVE2, text=T('軽さと温もりの中に', '名もない人々の指の時間')),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 P('yuki_z16', [36.3015, 139.884], (2200, 1700), text=T('これからも', '日本の伝統の奥にある謎を')),
 CARD('それではまた、', '次の謎で。', bg=BG_Y),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {23: '01', 52: '02', 78: '03', 111: '04', 135: '05', 158: '06', 187: '07', 213: '08', 259: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'tsumugi'}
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
       'title': '結城紬 撚らない糸の謎', 'title_en': 'Yuki-tsumugi: The Mystery of the Untwisted Thread', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・絵画・工芸・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。浮世絵・絵画・写真は結城そのものではなく参考の資料です',
                   '音声　VOICEVOX:青山龍星',
                   '糸・真綿・絣・機・布の図は、台本をもとにした模式図です。色は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
