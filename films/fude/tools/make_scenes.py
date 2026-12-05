#!/usr/bin/env python3
"""Scene assignment for 熊野筆 材料のない町の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(fude is this film's addition: a writing brush (axis and head), kinds of hair, blending, removing stray hairs, the mould (koma)
and a line drawn on paper, all schematics, not photographs; aizome (chain) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art (Japanese prints and paintings of writing, lacquer writing boxes,
Chinese brushes, a Nara-period sutra, and Stillfried & Co.'s album of 1870s photographs). Wikimedia Commons refused downloads from this environment.
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon)
KUMANO = [34.336, 132.585]; HIROSHIMA = [34.39, 132.46]; KURE = [34.25, 132.57]
NARA = [34.685, 135.83]; KYOTO = [35.01, 135.77]; OSAKA = [34.69, 135.50]; ARIMA = [34.7975, 135.2475]; SHOSO = [34.6914, 135.8397]
YOSHINO = [34.367, 135.86]; KOYA = [34.214, 135.585]; KII = [33.84, 135.77]; URAGA = [35.238, 139.72]; TOYOHASHI = [34.77, 137.39]
TOKYO = [35.68, 139.77]; SENDAI = [38.27, 140.87]; FUKUOKA = [33.59, 130.40]; NIIGATA = [37.92, 139.04]; KOCHI = [33.56, 133.53]
GSI_KEYS = ('kumano_z14', 'kumano_z16', 'arima_z16', 'shosoin_z17', 'koya_z15', 'yoshino_z15', 'uraga_z16')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kubo Shunman': '窪俊満', 'Yashima Gakutei': '八島岳亭', 'Ryūryūkyo Shinsai': '柳々居辰斎', 'Ikeda Shōen': '池田蕉園',
      'Kitagawa Utamaro': '喜多川歌麿', 'Raimund von Stillfried': 'シュティルフリート', 'Ryūsen': '竜仙', 'Horie Yorinao (Tōgen) 堀江透玄': '堀江透玄'}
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
JAPAN = {'c': [36.2, 136.0], 'w': 21}; WEST = {'c': [34.6, 134.3], 'w': 6.5}; HIRO = {'c': [34.35, 132.55], 'w': 1.3}; MID = {'c': [34.9, 135.3], 'w': 9}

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
def FU(mode, kicker=None, **kw): return {'layout': 'fude', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name): return CARD('だが、', 'この説にも弱点がある。', kicker=f'説 {n} · {name}')

GOAT, HORSE, TANUKI, WEASEL = '#EDE4CF', '#6A4E38', '#9C8466', '#C89A5C'
MIX = [GOAT, HORSE, TANUKI, WEASEL]
BL, RL = 1160, 1340      # label columns: right of the brush head / right of the hair bundle
SL = 1420                # right of the paper (stroke)
def brush(k='筆（模式図）', **kw): return FU('brush', k, **kw)
def stroke(k='紙に触れる穂先（模式図）', **kw): return FU('stroke', k, **kw)
def mix(k='毛を混ぜ合わせる（模式図）', **kw): return FU('mix', k, cols=MIX, **kw)
def sort(k='余計な毛を抜く（模式図）', **kw): return FU('sort', k, cols=[GOAT, TANUKI], **kw)
HAIRS = [{'label': 'ヤギ', 'col': GOAT, 'stiff': .25}, {'label': '馬', 'col': HORSE, 'stiff': .85, 'wd': 3}, {'label': 'タヌキ', 'col': TANUKI, 'stiff': .55}, {'label': 'イタチ', 'col': WEASEL, 'stiff': .75}]
PROC = [{'label': '毛を\n選ぶ', 'col': GOAT}, {'label': '脂を\n抜く', 'col': '#B9A27A'}, {'label': 'そろえて\n抜く', 'col': '#D8C49A'}, {'label': '混ぜる', 'col': WEASEL}, {'label': '型で\n整える', 'col': TANUKI}, {'label': '糸で\n締める', 'col': '#B03A2E'}]
def proc(hi=None, **kw): return AZ('chain', '穂首ができるまで', steps=PROC, hi=hi, dt=.22, **kw)
TH4 = [{'k': '説 1', 'name': '出稼ぎと\n行商'}, {'k': '説 2', 'name': '技を\n持ち帰る'}, {'k': '説 3', 'name': '学制の\n追い風'}, {'k': '説 4', 'name': '化粧筆\nへの転身'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
FLOW = [{'label': '行商が\n縁を結ぶ', 'col': '#B9A27A'}, {'label': '技を\n持ち込む', 'col': GOAT}, {'label': '学制が\n育てる', 'col': WEASEL}, {'label': '戦後の\n切り替え', 'col': '#E2A8A0'}]
def flow(hi=None, **kw): return AZ('chain', '1本の流れとして見ると', steps=FLOW, hi=hi, dt=.3, **kw)
THREE = [('佐々木為次', '摂津の有馬で学ぶ'), ('井上治平', '広島藩の御用の筆職人のもとで'), ('音丸常太', '有馬で学ぶ')]
def three(hi=()): return ROWS('熊野の筆づくりの元祖とされる3人（広島県の資料）', [{'k': k, 'v': v, 'hi': i in hi} for i, (k, v) in enumerate(THREE)])
def ktl(ev=(), spans=(), axis=(1820, 2000), step=20, **kw): return TL('熊野の筆の歩み', list(axis), step, list(ev), spans=list(spans), **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
E1834 = ev(1834, '有馬の技が伝わったとする資料', '1834年', 1); E1846 = ev(1846, '井上治平の言い伝え', '1846年ごろ', -1)
E1872 = ev(1872, '学制の発布', '1872年', 1); E1877 = ev(1877, '内国勧業博覧会で受賞', '1877年', -1)
E1900 = ev(1900, '小学校令の改正', '1900年', 1); E1911 = ev(1911, '日本教育博覧会で好評', '1911年', -1)
E1936 = ev(1936, '年に7000万本', '1936年', 1); E1947 = ev(1947, '学校の習字が取りやめに', '戦後', -1); E1971 = ev(1971, '学校の習字が戻る', '1971年', 1)
def hi_(e): return dict(e, hi=True)
def hist(**kw): return TL('筆の歩み', [700, 2100], 100, [{'y': 750, 'label': '正倉院の筆', 'sub': '奈良時代', 'side': 1}, {'y': 1840, 'label': '熊野で筆づくりが始まる', 'sub': '江戸時代の後期〜末期', 'side': -1, 'hi': True}], **kw)
SPAN_START = {'from': 1830, 'to': 1850, 'label': '言い伝えの年', 'hi': True}
PROD = [{'label': '明治元年', 'value': 15, 'text': '15万本'}, {'label': '明治6年', 'value': 140, 'text': '140万本'}, {'label': '1936年', 'value': 7000, 'text': '7000万本'}, {'label': '戦後', 'value': 1600, 'text': '1600万本'}]
def prod(n, hi=(), **kw): return BARS('熊野の筆の生産（年に）', [dict(p, hi=i in hi) for i, p in enumerate(PROD[:n])], max=8000, **kw)
SHARE = BARS('全国の生産に占める熊野の割合（2000年の時点）', [{'label': '毛筆', 'value': 80, 'text': '約8割', 'hi': True}, {'label': '画筆', 'value': 82, 'text': '8割超'}, {'label': '化粧筆', 'value': 82, 'text': '8割超'}], max=100, note='広島県の資料による')
USES3 = [{'k': '書道', 'name': '書く筆'}, {'k': '画筆', 'name': '絵を描く筆'}, {'k': '化粧筆', 'name': '化粧の筆'}]
BG_K = B('kumano_z16', KUMANO, 1700); BG_K14 = B('kumano_z14', KUMANO, 12000)
ST_ALBUM = '1870年代の写真'; ST_NIG = '二月堂焼経（奈良時代の写経）· 744年ごろ'; ST_SHUNMAN = '窪俊満「書を書く女」· 1793年'; ST_TENARAI = '池田蕉園「手習」· 1909年'
ST_MIRROR = '窪俊満「鏡を持つ女」· 1796年'; ST_MIRROR2 = '喜多川歌麿「鏡を見る二人の女」· 1790年代'; ST_SHINSAI = '柳々居辰斎「花の本と筆」（摺物）· 19世紀'
ST_NOBLE = '八島岳亭「書をしたためる貴人」· 1830年ごろ'; ST_FUDEZUTSU = '筆筒 · 1870年代初め'; ST_CNBRUSH = '筆とキャップ（中国）· 16世紀後半'
ST_UTENSILS = '文房具の根付（竜仙）· 19世紀半ば'; ST_YOSHINO = '葛飾北斎「吉野」· 1833年ごろ'; ST_OBAKU = '黄檗僧の書の巻物 · 17〜18世紀'; ST_SCRIPTS = '屏風「書体の異なる漢字と和歌」· 17世紀半ば'
HUBS = [TOKYO, OSAKA, SENDAI, FUKUOKA, NIIGATA, KOCHI]
def spread(note, t0=.2): return MAP(JAPAN, places=[PL(KUMANO, '熊野', -1, col='gold')], routes=[RT(KUMANO, p, None, col='gold', dashed=1, t=t0 + i * .12, wd=3) for i, p in enumerate(HUBS)], note=note)

S = [
 # はじめに (1-22)
 P('kumano_z16', KUMANO, (2200, 1600), text=T('筆の毛も軸の竹も取れない', '山あいの町')),
 MAP(JAPAN, places=[PL(KUMANO, '広島県 熊野町', -1, col='gold')], note='瀬戸内の山あいの町'),
 MAP(HIRO, places=[PL(KUMANO, '熊野町', 1, col='gold'), PL(HIROSHIMA, '広島市', -1), PL(KURE, '呉市', -1)], note='まわりを山に囲まれた盆地'),
 P('kumano_z14', KUMANO, (15000, 11000), text=T('平らな土地は少なく', '田畑だけで暮らすのは難しかった')),
 CARD('筆の都', kicker='今では', fs=120, gold=1, bg=BG_K),
 BARS('毛筆の全国の生産（2000年の時点）', [{'label': '熊野', 'value': 80, 'text': 'およそ8割', 'hi': True}, {'label': 'ほかの産地', 'value': 20, 'text': '残り'}], max=100, note='広島県の資料による'),
 SHARE,
 CARD('およそ10人に1人', kicker='町の人の', sub='何らかの形で筆づくりに関わる', fs=96, gold=1),
 CARD('だが、ここには', '大きな矛盾がある。'),
 brush(hi='head', labels=[LB('穂になる獣の毛', BL, 360), LB('熊野の山ではほとんど取れない', BL, 440, hi=1, s=36)]),
 brush(hi='head', labels=[LB('今使われる毛の多くは', BL, 360), LB('中国やカナダなどから', BL, 440, hi=1)]),
 brush(hi='axis', labels=[LB('軸になる竹や木も', 300, 330), LB('岡山県などから仕入れる', 300, 410, hi=1)]),
 MAP(WEST, places=[PL(KUMANO, '熊野', -1, col='gold'), PL(OSAKA, '大阪', 1), PL(KYOTO, '京都', 1)], note='大きな町からも遠い'),
 THEO('熊野に足りなかったもの', [{'k': '材料', 'name': '毛も竹も\n取れない'}, {'k': '買い手', 'name': '大きな町が\n遠い'}], hi=[0, 1]),
 THEO('熊野に足りなかったもの', [{'k': '材料', 'name': '毛も竹も\n取れない'}, {'k': '買い手', 'name': '大きな町が\n遠い'}, {'k': '伝統', 'name': '古い都から\n遠い'}], hi=[2]),
 CARD('筆の産地になる理由は、', 'どこにも見当たらない。', fs=64),
 P('nigatsudo', span=(2200, 1600), stamp=ST_NIG, text=T('筆といえば', '奈良や京都のような古い都の技')),
 P('st_valley', span=(2200, 1800), stamp=ST_ALBUM, text=T('日本一の座にあるのは', '江戸の終わりに始めた山の町')),
 CARD('材料のない町は、', 'なぜ筆の日本一になれたのか。', fs=64, bg=BG_K),
 P('scripts', span=(2300, 1250), stamp=ST_SCRIPTS),
 P('shunman', span=(2200, 1700), stamp=ST_SHUNMAN),
 CARD('気に入っていただけたら、', 'チャンネル登録をお願いします。', bg=BG_K),
 # 01 毛と竹の道具 (23-47)
 CH('01', '毛と竹の道具', '筆とは何か', B('brushbox', None, 2200, .3)),
 brush(split=1, labels=[LB('2つの部分', 300, 380, '1本の筆は')]),
 brush(split=1, labels=[LB('穂首', 1300, 380, '墨を含ませて字を書く', hi=1, s=48), LB('軸', 560, 420, '手で持つ', s=48)]),
 brush(hi='head', labels=[LB('穂首', BL, 360, s=48), LB('動物の毛を束ねたもの', BL, 440, hi=1)]),
 FU('hairs', '穂首に使われる毛（模式図）', items=HAIRS),
 FU('hairs', '穂首に使われる毛（模式図）', items=HAIRS, labels=[LB('硬さ · 太さ · 墨の含み方が違う', 960, 290, al='center', s=36)]),
 FU('hairs', '硬い毛とやわらかい毛（模式図）', items=[{'label': '硬い毛', 'sub': '線に張りを与える', 'col': HORSE, 'stiff': .95, 'wd': 3}, {'label': 'やわらかい毛', 'sub': '墨をたっぷり抱える', 'col': GOAT, 'stiff': .1}]),
 mix(labels=[LB('何種類もの毛を', RL, 440), LB('混ぜ合わせる', RL, 520, hi=1)]),
 THEO('毛の使い方', [{'k': '海外の筆', 'name': '1種類か\n2種類'}, {'k': '日本の筆', 'name': '何種類も\n混ぜる'}], hi=[1]),
 CARD('筆は、なぜ', '扱いの難しい道具なのか。'),
 brush(labels=[LB('鉛筆のような', BL, 360), LB('硬い芯がない', BL, 440, hi=1)]),
 stroke(labels=[LB('触れた瞬間に開き', SL, 440), LB('離れた瞬間にまとまる', SL, 520)]),
 stroke(labels=[LB('開きと戻りが', SL, 440), LB('線の太さと勢いを決める', SL, 520, hi=1, s=36)]),
 stroke(bad='kasure', labels=[LB('毛先がそろわないと', SL, 440), LB('線がかすれる', SL, 520, hi=1)]),
 stroke(bad='dull', labels=[LB('毛が多すぎると', SL, 440), LB('穂先が鈍くなる', SL, 520, hi=1)]),
 P('shunman', [1500, 1000, 0], (1500, 1150), stamp=ST_SHUNMAN, text=T('筆の値打ちは', '書いたときの手応えで決まる')),
 mix(labels=[LB('毛の1本1本の', RL, 440), LB('選び方と並べ方', RL, 520, hi=1)]),
 CARD('筆の良し悪しは、', '目に見えないところで決まる。', fs=64),
 P('kumano_z14', KUMANO, (13000, 10000), text=T('熊野の筆は', '海の外でも知られている')),
 THEO('戦後の熊野', USES3, hi=[1, 2]),
 CARD('ドイツやフランスやイギリスの品と比べても', '優れているという評判', kicker='油絵用の筆 · 研究者の報告', fs=50),
 P('mirror', span=(1750, 2000), stamp=ST_MIRROR, text=T('化粧筆 · 1990年代', '海外の化粧品ブランドと取引')),
 CARD('150社あまり', kicker='ある工房が化粧筆を納める先', sub='国内外', fs=110, gold=1),
 P('mirror2', span=(1000, 1500), stamp=ST_MIRROR2, text=T('日本の筆の技が', '海外の化粧台にまで')),
 CARD('その筆の技は、', 'いつどこから入ってきたのか。', fs=64),
 # 02 1000年をこえる筆の道 (48-72)
 CH('02', '1000年をこえる筆の道', '筆の歴史', B('nigatsudo', None, 2200, .3)),
 MAP({'c': [34.8, 127.0], 'w': 26}, places=[PL([34.0, 117.6], '中国大陸', -1), PL(NARA, '奈良', 1, col='gold')], routes=[RT([34.0, 117.6], NARA, None, col='gold', dashed=1, t=.3, wd=3)], note='筆は中国で古くから · 日本には大陸から伝わった'),
 P('shosoin_z17', SHOSO, (1500, 1250), rings=[{'at': SHOSO, 'r': 60, 'label': '正倉院', 'side': 1, 'col': 'gold', 'sub': '奈良時代の筆が伝わるとされる'}], text=T('奈良', '東大寺の正倉院')),
 P('nigatsudo', span=(2000, 1500), stamp=ST_NIG, text=T('1000年以上前の都', '役人や僧が筆で文字を書き写した')),
 P('nigatsudo', [1700, 900, 0], (1300, 1000), stamp=ST_NIG, text=T('筆がなければ', '1行も生まれなかった')),
 CARD('空海が唐で筆づくりを学び、', '大和の人々に伝えた', kicker='奈良に残る言い伝え', fs=60),
 CARD('ただしこれは伝承。', '確かな記録の裏づけはない。', fs=64),
 MAP(WEST, places=[PL(NARA, '奈良', 1, col='gold'), PL(KYOTO, '京都', 1, col='gold')], note='筆の技は長いあいだ都やその近くで'),
 P('noble', span=(2000, 1900), stamp=ST_NOBLE, text=T('筆を買うのも使うのも', '都の役人や僧や学者')),
 MAP(WEST, places=[PL(NARA, '奈良', 1, col='gold'), PL(KYOTO, '京都', 1, col='gold'), PL(ARIMA, '有馬', -1, col='gold')], note='古くからの筆の産地'),
 P('arima_z16', ARIMA, (2200, 1700), rings=[{'at': ARIMA, 'r': 120, 'label': '有馬温泉', 'side': 1, 'col': 'gold'}], text=T('有馬の筆', '湯治客のみやげとしても')),
 CARD('年に350万本', kicker='明治の中ごろの有馬', sub='作ったという記録もある', fs=100, gold=1),
 hist(),
 ktl(spans=[SPAN_START]),
 ktl([E1834, E1846], spans=[SPAN_START]),
 CARD('およそ180年前', kicker='遅いほうを取っても', fs=110, gold=1),
 P('uraga_z16', URAGA, (2200, 1700), text=T('ペリーの黒船が', '浦賀に現れる少し前')),
 hist(note='1000年以上も遅れて名乗りを上げた産地'),
 CARD('遅れてきた町が、', '古い都の産地を追い越していく。', fs=64),
 prod(3, hi=(2,), note='1936年 · 記録による'),
 CARD('日本の人口に近い数の筆を、', '毎年送り出していた。', fs=60),
 spread('山あいの盆地から全国へ'),
 hist(note='1000年の歴史を持つ産地を、わずか100年ほどで'),
 CARD('筆は、どのようにして', '作られるのか。'),
 proc(),
 # 03 1本の筆ができるまで (73-102)
 CH('03', '1本の筆ができるまで', '穂首と軸', B('fudezutsu', None, 2000, .3)),
 brush(split=1, labels=[LB('穂首をつくる', 1300, 380, hi=1), LB('軸をつくる', 560, 420), LB('ほとんどが職人の手作業', 960, 760, al='center', s=34)]),
 proc(0),
 FU('hairs', '同じヤギの毛でも（模式図）', items=[{'label': 'ある部分の毛', 'sub': '硬く短い', 'col': GOAT, 'stiff': .9}, {'label': '別の部分の毛', 'sub': 'やわらかく長い', 'col': GOAT, 'stiff': .15}]),
 FU('hairs', '同じヤギの毛でも（模式図）', items=[{'label': 'ある部分の毛', 'sub': '硬く短い', 'col': GOAT, 'stiff': .9}, {'label': '別の部分の毛', 'sub': 'やわらかく長い', 'col': GOAT, 'stiff': .15}], labels=[LB('1束ずつ指先で確かめる', 960, 290, al='center', s=36)]),
 CARD('毛を見極める目', kicker='筆づくりで最も大切な力', fs=100, gold=1),
 proc(1),
 stroke(bad='kasure', labels=[LB('脂が残っていると', SL, 440), LB('墨をはじく', SL, 520, hi=1)]),
 CARD('灰を使って脂抜き', kicker='奈良の筆づくりで伝えられる方法', fs=84),
 sort(labels=[LB('逆向きの毛 · 先の切れた毛', RL, 440), LB('1本ずつ取り除く', RL, 520, hi=1)]),
 stroke(bad='kasure', labels=[LB('1本でも見落とすと', SL, 440), LB('線の端がささくれる', SL, 520, hi=1)]),
 sort(labels=[LB('地味な作業', RL, 440), LB('手抜きすれば筆にならない', RL, 520, hi=1, s=36)]),
 proc(3),
 mix(labels=[LB('重ねては分け', RL, 440), LB('また重ねる', RL, 520, hi=1)]),
 mix(uneven=1, labels=[LB('混ぜ方が偏ると', RL, 440, '穂の中にむらができる')]),
 stroke(labels=[LB('線が急に細くなる', SL, 440, '混ぜむらのせい')]),
 FU('koma', 'コマで形を整える（模式図）', mix=MIX, labels=[LB('小さな型に入れて', 1180, 440), LB('穂の形に整える', 1180, 520, hi=1)]),
 FU('koma', '穂先のつくり方（模式図）', cut=1),
 FU('koma', '穂先のつくり方（模式図）', cut=1, labels=[LB('先を切れば、肌や紙に当たったときの柔らかさが失われる', 960, 330, al='center', s=34)]),
 brush(thread=1, labels=[LB('形の決まった穂は', BL, 360), LB('根元を糸で固く締める', BL, 440, hi=1)]),
 brush(join=1, thread=1, labels=[LB('軸に差し込んで', 300, 380), LB('ようやく1本の筆に', 300, 460, hi=1)]),
 proc(note='小さな仕事の積み重ね'),
 proc(0),
 proc(1),
 proc(2),
 proc([3, 4, 5]),
 proc(note='どれか1つが欠けても、まっすぐな線は引けない'),
 P('st_women', span=(2000, 1700), stamp=ST_ALBUM, text=T('親から子へ', '師匠から弟子へ')),
 CARD('毛の手ざわりを指先で', '覚えるには長い年月。', fs=64),
 P('st_valley', span=(1800, 1500), stamp=ST_ALBUM, text=T('山あいの村の誰かが一代で', '村じゅうに広められるだろうか')),
 # 04 研究者が見た空白 (103-123)
 CH('04', '研究者が見た空白', '研究はどこまで迫っているのか', B('kumano_z16', KUMANO, 2000)),
 P('kumano_z16', KUMANO, (1900, 1500), text=T('熊野の筆を調べた大学の研究者', '論文の中で率直に')),
 CARD('なぜ始まり、なぜ全国一に？', '必ずしもはっきりしない。', kicker='研究者の論文', fs=60),
 P('obaku', span=(2300, 1000), stamp=ST_OBAKU, text=T('理由は単純', '歴史を語る古い文書が少ない')),
 ROWS('残っている記録', [('言い伝えを後から書き留めたもの', 'ある')]),
 ROWS('残っている記録', [('言い伝えを後から書き留めたもの', 'ある'), ('同じ時代の記録', 'ほとんど見つかっていない', 1)]),
 CARD('もう1つ、', '見逃せない指摘。'),
 THEO('熊野やその近くになかったもの', [{'k': '材料', 'name': '毛の産地'}, {'k': '買い手', 'name': '筆を大量に\n買う町'}], hi=[0, 1]),
 CARD('筆の産業を生む条件が、', '何ひとつ見当たらない。', fs=64),
 MAP(MID, places=[PL(NARA, '奈良', 1, col='gold'), PL(TOYOHASHI, '豊橋', 1, col='gold'), PL(OSAKA, '大阪', -1), PL(KUMANO, '熊野', -1)], note='他の産地は大きな町の近くに'),
 CARD('熊野の発展は、', '特異だ。', kicker='研究者の論文'),
 P('kumano_z14', KUMANO, (14000, 11000), text=T('材料も買い手もない場所で', '人はなぜ筆を作り始めたのか')),
 CARD('残された記録は、', 'はっきりと答えてくれない。', fs=64),
 CARD('統計も、', 'きれいにそろっているわけではない。', fs=64),
 ROWS('1975年と1976年の資料', [('会社の数', '大きく食い違う'), ('働く人の数', '大きく食い違う')]),
 ROWS('1975年と1976年の資料', [('会社の数', '大きく食い違う'), ('働く人の数（ある資料）', '2000人'), ('働く人の数（別の資料）', '4600人', 1)]),
 CARD('数え方が、', 'そろっていなかったのだろう。', kicker='研究者の推し量り'),
 CARD('近い時代の数字でさえ、', 'これだけ揺れる。'),
 P('st_farm', span=(2200, 1800), stamp=ST_ALBUM, text=T('江戸時代の始まりの姿', '記録だけで確かめるのは難しい')),
 th4(),
 th4(note='1つずつ見ていく'),
 # 05 出稼ぎと行商の道 (124-147)
 CH('05', '出稼ぎと行商の道', '説 1', B('st_cedar', None, 2200, .3)),
 P('st_terrace', span=(2200, 1800), stamp=ST_ALBUM, text=T('耕地が少なく', '農作業のない時期は村の外へ')),
 MAP(WEST, places=[PL(KUMANO, '熊野（広島）', -1, col='gold'), PL(KII, '紀州の熊野地方', 1), PL(YOSHINO, '大和の吉野', 1)], routes=[RT(KUMANO, YOSHINO, None, col='gold', dashed=1, wd=3), RT(KUMANO, KII, None, col='gold', dashed=1, t=.35, wd=3)], note='出稼ぎの行き先'),
 P('koya_z15', KOYA, (6500, 5000), rings=[{'at': KOYA, 'r': 700, 'label': '高野山', 'side': 1, 'col': 'gold'}], text=T('山仕事や川での木材運び', '高野山へ登る人の荷物運び')),
 MAP(WEST, places=[PL(KUMANO, '熊野', -1), PL(YOSHINO, '吉野', 1), PL(NARA, '奈良', 1, col='gold')], routes=[RT(YOSHINO, NARA, None, col='gold', dashed=1, wd=3), RT(NARA, KUMANO, None, col='gold', dashed=1, t=.5, wd=3)], note='帰り道には奈良を通った'),
 P('utensils', span=(1900, 1700), stamp=ST_UTENSILS, text=T('奈良は', '古くから筆と墨の産地')),
 P('st_cedar', span=(2200, 1800), stamp=ST_ALBUM, text=T('筆と墨を仕入れ', '売り歩きながら郷里へ')),
 MAP(WEST, places=[PL(KUMANO, '熊野', -1, col='gold'), PL(NARA, '奈良', 1, col='gold')], routes=[RT(NARA, KUMANO, '筆と墨', col='gold', dashed=1, wd=3)], note='熊野と筆の結びつき（広島県の資料）'),
 brush(labels=[LB('軽くてかさばらない', BL, 360), LB('背負って遠くまで', BL, 440, hi=1)]),
 P('shinsai', span=(2100, 1800), stamp=ST_SHINSAI, text=T('江戸の後期', '読み書きを習う子どもが増えた')),
 P('st_cedar', [1200, 900, 0], (1700, 1400), stamp=ST_ALBUM, text=T('情景を', '思い浮かべてみたい')),
 P('yoshino', span=(2300, 1600), stamp=ST_YOSHINO, text=T('吉野の山で働いた男が', '筆の束を背負って西へ')),
 P('st_farm', [1200, 1000, 0], (1700, 1400), stamp=ST_ALBUM, text=T('売れ残った筆を囲炉裏ばたで', '子どもたちがのぞき込んだ？')),
 AZ('chain', '売る側から作る側へ？', steps=[{'label': '仕入れる', 'col': '#B9A27A'}, {'label': '売り歩く', 'col': GOAT}, {'label': '自分たちで\n作る？', 'col': WEASEL}], hi=1),
 AZ('chain', '売る側から作る側へ？', steps=[{'label': '仕入れる', 'col': '#B9A27A'}, {'label': '売り歩く', 'col': GOAT}, {'label': '自分たちで\n作る？', 'col': WEASEL}], hi=2),
 CARD('行商には、', 'もう1つの利点があった？'),
 spread('各地を歩けば、売れる筆と嫌われる筆が分かる'),
 AZ('chain', '書き手を知る者が作り手に回れば', steps=[{'label': '書き手の声', 'col': GOAT}, {'label': '売れる筆を\n狙って作る', 'col': WEASEL}], hi=1),
 THEO('作る技より先に', [{'k': '1', 'name': '売る道'}, {'k': '2', 'name': '買い手の声'}], hi=[0, 1]),
 WEAK(1, '出稼ぎと行商'),
 CARD('出稼ぎや行商をした村は、', '熊野だけではなかったはず。', fs=60),
 THEO('大きな隔たり', [{'k': '売る', 'name': '筆を売る'}, {'k': '作る', 'name': '筆を作る'}], hi=[1]),
 mix(labels=[LB('売り歩く知恵だけで', RL, 440), LB('手の技は身につかない', RL, 520, hi=1)]),
 CARD('では、作る技は', 'どこから来たのか。'),
 # 06 技を持ち帰った人々 (148-174)
 CH('06', '技を持ち帰った人々', '説 2', B('arima_z16', ARIMA, 2200)),
 three(),
 three((0,)),
 ktl([hi_(E1834)]),
 three((1,)),
 ktl([E1834, hi_(E1846)]),
 three((2,)),
 P('arima_z16', ARIMA, (1800, 1400), text=T('有馬', '当時から知られた筆の町')),
 CARD('120戸を超える家', kicker='明治の中ごろの有馬', sub='筆づくりに携わっていたという記録', fs=90, gold=1),
 MAP(WEST, places=[PL(KUMANO, '熊野', -1, col='gold'), PL(ARIMA, '有馬', 1, col='gold')], routes=[RT(KUMANO, ARIMA, None, col='gold', dashed=1, wd=3)], note='筆の町へ技を学びに'),
 three((0, 1, 2)),
 MAP(HIRO, places=[PL(KUMANO, '熊野', 1, col='gold'), PL(HIROSHIMA, '広島（藩の城下）', -1)], note='広島藩も地元での筆づくりを勧めたとされる'),
 CARD('藩の後押しが、', '根づくきっかけの1つに？'),
 MAP(WEST, places=[PL(KUMANO, '熊野・広島藩', -1, col='gold'), PL(ARIMA, '有馬', 1), PL(NARA, '奈良', 1)], routes=[RT(p, KUMANO, None, col='gold', dashed=1, t=.2 + i * .2, wd=3) for i, p in enumerate([ARIMA, HIROSHIMA, NARA])], note='技の入り口は1つではなかった？'),
 MAP(WEST, places=[PL(KUMANO, '熊野・広島藩', -1, col='gold'), PL(ARIMA, '有馬', 1), PL(NARA, '奈良', 1)], routes=[RT(p, KUMANO, None, col='gold', dashed=1, t=.2 + i * .2, wd=3) for i, p in enumerate([ARIMA, HIROSHIMA, NARA])], note='いくつもの道筋が、それぞれ言い伝えに'),
 P('st_village', span=(2200, 1700), stamp=ST_ALBUM, text=T('技を分け合えば', '村はやがて1つの仕事場のように')),
 P('st_farm', span=(2000, 1650), stamp=ST_ALBUM, text=T('情景は', 'こうだ')),
 sort(labels=[LB('土間に毛を広げ', RL, 440), LB('1本ずつ毛の向きを見せる', RL, 520, hi=1, s=36)]),
 P('st_men', span=(1900, 1600), stamp=ST_ALBUM, text=T('若者は男の指先を見つめ', '同じ手つきをまねてみる')),
 stroke(bad='kasure', labels=[LB('最初の筆は', SL, 440), LB('穂先がそろわなかった？', SL, 520, hi=1)]),
 P('st_village', [1500, 900, 0], (1600, 1300), stamp=ST_ALBUM, text=T('冬が来るたびに', '同じ土間に人が集まった')),
 WEAK(2, '技を持ち帰った人々'),
 CARD('3人の名前や年は、', '資料によって少しずつ違う。', fs=60),
 ROWS('2人目の元祖の名', [('井上治平', '広島県の資料'), ('井上弥助', 'とする言い伝えも', 1)]),
 CARD('同じ時代の記録で', '確かめられる話ではない。', fs=64),
 P('kumano_z16', KUMANO, (1700, 1350), text=T('1人や2人が技を伝えただけで', 'なぜ村全体が産地に？')),
 CARD('その答えは、', 'この説だけでは見えてこない。', fs=64),
 # 07 学制という追い風 (175-198)
 CH('07', '学制という追い風', '説 3', B('tenarai', None, 2200, .3)),
 ktl([hi_(E1872)], axis=(1860, 1940), step=10),
 P('tenarai', span=(2300, 1900), stamp=ST_TENARAI, text=T('読み書きの練習には', '毛筆が使われた')),
 spread('日本じゅうの子どもが筆を必要とする時代'),
 prod(1, hi=(0,)),
 prod(2, hi=(1,)),
 CARD('およそ9倍', kicker='わずか数年で', fs=120, gold=1),
 ktl([E1872, hi_(E1877)], axis=(1860, 1940), step=10),
 ktl([E1872, E1877], spans=[{'from': 1895, 'to': 1930, 'label': '最盛期', 'hi': True}], axis=(1860, 1940), step=10),
 P('tenarai', [1200, 1150, 0], (1500, 1250), stamp=ST_TENARAI, text=T('とくに熊野は', '子どもが使う学童用の筆を多く')),
 AZ('chain', '学校が増えるほど', steps=[{'label': '学校が\n増える', 'col': GOAT}, {'label': '子どもが\n筆を使う', 'col': '#D8C49A'}, {'label': '注文が\n増える', 'col': WEASEL}], hi=2),
 ktl([E1872, E1877, hi_(E1900)], axis=(1860, 1940), step=10),
 AZ('chain', '学校が増えるほど', steps=[{'label': '学校が\n増える', 'col': GOAT}, {'label': '子どもが\n筆を使う', 'col': '#D8C49A'}, {'label': '注文が\n増える', 'col': WEASEL}], hi=[0, 1, 2]),
 ktl([E1872, E1877, E1900, hi_(E1911)], axis=(1860, 1940), step=10),
 P('tenarai', span=(2100, 1750), stamp=ST_TENARAI, text=T('情景を', '思い浮かべてみたい')),
 P('tenarai', [1100, 1100, 0], (1300, 1100), stamp=ST_TENARAI, text=T('半紙を広げて', '筆に墨をつける子どもたち')),
 P('st_street2', span=(2100, 1750), stamp=ST_ALBUM, text=T('遠い山あいの町で', '家族が夜なべをして作った？')),
 AZ('chain', '家ごとの分業（後の時代の記録）', steps=[{'label': '穂を整える', 'col': GOAT}, {'label': '軸を仕上げる', 'col': '#C9A463'}, {'label': '名を彫る', 'col': '#8E6E3E'}]),
 WEAK(3, '学制という追い風'),
 MAP(MID, places=[PL(KUMANO, '熊野', -1, col='gold'), PL(NARA, '奈良', 1), PL(TOYOHASHI, '豊橋', 1)], note='学制による筆の需要は全国の産地に'),
 MAP(MID, places=[PL(KUMANO, '熊野', -1), PL(NARA, '奈良', 1, col='gold'), PL(TOYOHASHI, '豊橋', 1, col='gold')], note='奈良にも豊橋にも、同じ追い風'),
 CARD('なぜその風を、', '熊野だけが最も大きく？'),
 CARD('追い風があったことは確かでも、', '抜け出した理由までは説明しきれない。', fs=52),
 CARD('しかもその風は、', 'やがて逆向きに吹く。'),
 # 08 化粧筆への転身 (199-234)
 CH('08', '化粧筆への転身', '説 4', B('mirror', None, 2000, .3)),
 ktl([E1936, hi_(E1947)], axis=(1920, 2000), step=10),
 prod(4, hi=(3,)),
 prod(4, hi=(2, 3), note='1936年の4ぶんの1にも届かない'),
 CARD('全国の産地が、', '同じ苦しさを味わった。'),
 THEO('書道の筆で培った技を', USES3, hi=[1, 2]),
 CARD('3年から4年', kicker='1980年ごろから · ある工房', sub='自分たちの化粧筆を作り上げるまで', fs=110, gold=1),
 THEO('書道の筆と化粧の筆', [{'k': '違い 1', 'name': '毛の\n柔らかさ'}, {'k': '違い 2', 'name': '穂の形'}], hi=[0, 1]),
 proc(note='同じ技を土台に、作り方を一から組み立て直す'),
 mix(labels=[LB('紙の上でも', RL, 440), LB('肌の上でも', RL, 520, hi=1)]),
 ktl([E1936, E1947, hi_(E1971)], axis=(1920, 2000), step=10),
 THEO('3本の柱', USES3, hi=[0, 1, 2]),
 P('mirror', [900, 1400, 0], (1500, 1400), stamp=ST_MIRROR, text=T('情景は', 'こうだ')),
 P('mirror2', span=(1000, 1400), stamp=ST_MIRROR2, text=T('注文が減った工房で', '化粧の筆を頬に当てて確かめる')),
 brush(cols=[GOAT, '#F4EEDF'], wd=130, labels=[LB('紙の上で試してきた手つきが', BL, 340, s=36), LB('今度は肌の上で', BL, 420, hi=1)]),
 CARD('国民栄誉賞の記念品に', kicker='2011年 · サッカー日本女子代表', sub='熊野の会社が作った化粧筆', fs=72, gold=1),
 WEAK(4, '化粧筆への転身'),
 ktl([E1936, E1947, E1971], note='説明できるのは、戦後に生き残った理由', axis=(1920, 2000), step=10),
 CARD('なぜ江戸時代の熊野で始まったのか。', 'その問いには答えていない。', fs=56),
 prod(3, hi=(2,), note='戦前の時点で、すでに全国有数の産地'),
 CARD('切り替えの力は、強さの結果かもしれない。', '原因とは言い切れない。', fs=52),
 th4(),
 th4(hi=[0, 1]),
 th4(hi=[2, 3]),
 CARD('どの説にも筋が通り、', 'どの説も決め手を欠く。'),
 CARD('おそらく答えは、', '1つの説の中にはない。'),
 flow([0, 1, 2]),
 flow([3]),
 flow(note='いくつもの偶然と工夫が重なって'),
 CARD('どれか1つが欠けていたら、', '今の熊野はなかった？'),
 proc(note='4つの説は、1本の筆の工程のように'),
 proc([0, 3, 4, 5]),
 flow([0, 1, 2, 3], note='どれも欠かせなかった？'),
 CARD('だが、それを裏づける', '同じ時代の記録はまだない。', fs=60),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 09 今も続く筆の都 (235-274)
 CH('09', '今も続く筆の都', '熊野の筆のいま', B('kumano_z16', KUMANO, 2000)),
 CARD('伝統的工芸品', kicker='1975年 · 広島県で初めて国が指定', fs=96, gold=1),
 proc([0, 1, 2, 3, 4, 5], note='すべての工程を職人が手作業で'),
 P('kumano_z16', KUMANO, (1500, 1200), text=T('国が認めた伝統工芸士', '町で筆づくりの技をつなぐ')),
 CARD('22人', kicker='熊野筆の伝統工芸士（2013年の時点）', fs=140, gold=1),
 CARD('筆まつり', kicker='毎年秋分の日', fs=120, gold=1),
 P('kumano_z16', KUMANO, (1900, 1500), text=T('1935年から続く行事', '使い終えた筆に感謝を捧げる')),
 brush(labels=[LB('大きな筆で書く実演', BL, 360), LB('筆の踊り', BL, 440, hi=1)]),
 three((0, 1, 2)),
 CARD('町の人口の倍ほど', kicker='例年の人出', sub='と紹介されている', fs=96, gold=1),
 P('tenarai', span=(2200, 1800), stamp=ST_TENARAI, text=T('1931年から毎年', '全国の子どもの書や絵の展覧会')),
 CARD('数十万点', kicker='全国の小学生や中学生から', fs=130, gold=1),
 CARD('筆の日', kicker='春分の日 · 町が定めた', fs=120, gold=1),
 P('shunman', span=(2200, 1700), stamp=ST_SHUNMAN, text=T('町の人が筆を持ち', '書いたり描いたりする催し')),
 P('kumano_z16', KUMANO, (1300, 1050), text=T('町には筆の博物館', '職人の手つきを間近に')),
 CARD('もちろん、すべてが', '順調なわけではない。'),
 CARD('筆づくりに携わる人は、', '少しずつ減っている。'),
 brush(hi='head', labels=[LB('毛の材料は海の外に頼る', BL, 360), LB('新しい素材の工夫も', BL, 440, hi=1)]),
 proc(note='江戸の土間で始まったころから変わらない骨組み'),
 CARD('変わったのは、', '筆が向かう先。'),
 AZ('chain', '筆が向かう先', steps=[{'label': '習字の筆', 'col': GOAT}, {'label': '絵の筆', 'col': WEASEL}, {'label': '化粧の筆', 'col': '#E2A8A0'}], hi=[0, 1, 2]),
 AZ('chain', '筆が向かう先', steps=[{'label': '習字の筆', 'col': GOAT}, {'label': '絵の筆', 'col': WEASEL}, {'label': '化粧の筆', 'col': '#E2A8A0'}], hi=[0, 1, 2], note='用途を変えながら、同じ手の技を受け継いできた'),
 P('fudezutsu', span=(1700, 1900), stamp=ST_FUDEZUTSU, text=T('あなたの家の引き出しにも', '1本の筆がしまわれていないか')),
 P('shinsai', [1500, 1500, 0], (1700, 1500), stamp=ST_SHINSAI, text=T('書き初めの筆、年賀状の筆', '毎朝手に取る化粧の筆')),
 brush(hi='axis', labels=[LB('その筆の軸に', 300, 330), LB('熊野の名が刻まれていることも', 300, 410, hi=1)]),
 spread('180年のあいだに、日本じゅうの手元へ'),
 sort(labels=[LB('誰かが毛を1本ずつ選び', RL, 440), LB('穂先をそろえてきた', RL, 520, hi=1)]),
 proc(note='その積み重ねが、1本の筆の中にある'),
 brush(inked=1, labels=[LB('作った人の手の記憶を', BL, 360), LB('運ぶ道具', BL, 440, hi=1)]),
 stroke(labels=[LB('名前も残らない', SL, 440), LB('職人たちの指先', SL, 520, hi=1)]),
 CARD('すごいと声高に言う必要は、', 'ないのかもしれない。', fs=64),
 P('kumano_z14', KUMANO, (16000, 12000), text=T('穂先の向こうにある', '山あいの町を少しだけ')),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0, 1]),
 th4('あなたはどの説？', hi=[2, 3]),
 CARD('あるいは、まだ誰も', '思いついていない理由が？'),
 COMMENT('筆の思い出を', 'コメントでぜひお聞かせください'),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 P('kumano_z16', KUMANO, (2200, 1700), text=T('これからも', 'この国の伝統に残る謎を1つずつ')),
 CARD('それではまた、', '次の謎で。', bg=BG_K),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {23: '01', 48: '02', 73: '03', 103: '04', 124: '05', 148: '06', 175: '07', 199: '08', 235: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'fude'}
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
       'title': '熊野筆 材料のない町の謎', 'title_en': 'Kumano Brushes: The Town Without Materials', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・絵画・工芸・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。浮世絵・絵画・写真は熊野そのものではなく参考の資料です',
                   '音声　VOICEVOX:青山龍星',
                   '筆・毛・工程の図は、台本をもとにした模式図です。色は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
