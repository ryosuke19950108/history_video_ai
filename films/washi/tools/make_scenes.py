#!/usr/bin/env python3
"""Scene assignment for 千年もつ和紙の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; the one-word steps 刈る。…干す。 are joined into one line by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (washi is this film's addition: fibres in water, kozo bark in layers, the vat and the sugeta, cellulose and acid,
a koseki fragment front and back, a kozo stump, a thin repair patch, sheets drying on a board — all schematics without figures, not photographs;
aizome (chain) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art and the Art Institute of Chicago (Nara-period sutra paper, a Tang sutra,
a Dunhuang print, Heian/Edo writing, ukiyo-e of letters, shoji and umbrellas, origata, Gilbert Stuart's Washington, Stillfried & Co.'s 1870s photographs).
No public-domain picture of papermaking itself was found, so the process is drawn. Wikimedia Commons refused downloads from this environment.
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon)
SHOSOIN = [34.6913, 135.8398]; NARA = [34.685, 135.83]; MINO = [35.5445, 136.9095]; OGAWA = [36.0565, 139.2615]; HCHICHIBU = [36.06, 139.19]
MISUMI = [34.7825, 131.9615]; CHIKUZEN = [33.55, 130.45]; BUZEN = [33.62, 131.05]; MINO_P = [35.55, 136.85]
LUOYANG = [34.62, 112.45]; KOGURYO = [39.02, 125.75]; KAYA = [35.1, 128.6]; TOKYO = [35.68, 139.77]
GSI_KEYS = ('shosoin', 'mino', 'ogawa', 'misumi', 'nara')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kitagawa Utamaro': '喜多川歌麿', 'Suzuki Harunobu': '鈴木春信', 'Utagawa Hiroshige': '歌川広重', 'Okumura Masanobu': '奥村政信',
      'Tsukioka Yoshitoshi': '月岡芳年', 'Kubo Shunman': '窪俊満', 'Ikeda Shōen': '池田蕉園', 'Myōe Kōben': '明恵', 'Gilbert Stuart': 'ギルバート・スチュアート',
      'Yashima Gakutei': '八島岳亭', 'Jan Collaert I': 'ヤン・コラールト', 'Katsukawa Shunshō': '勝川春章', 'Zhong Shaojing': '鍾紹京', 'Lei Yanmei': '雷延美',
      'Emperor Shirakawa': '白河天皇', 'Tosa School': '土佐派', 'Raimund von Stillfried': 'シュティルフリート'}
PHOTO = {}
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if not r['source'].startswith('GSI'):
        c = r['credit']
        for en, ja in JA.items(): c = c.replace(en, ja)
        c = re.sub(r'(Unknown|Unidentified)[^・]*・', '', c); c = c.replace('勝川春章\u3000勝川春章', '勝川春章')
        PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c
A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'
JAPAN = {'c': [35.6, 135.0], 'w': 17}; WJ = {'c': [34.6, 133.3], 'w': 11}; EA = {'c': [35.5, 122.0], 'w': 36}; KOREA = {'c': [36.5, 130.0], 'w': 15}; MINOV = {'c': [35.45, 136.9], 'w': 3}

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
def WS(mode, kicker=None, **kw): return {'layout': 'washi', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name): return CARD('だが、', 'この説にも弱点がある。', kicker=f'説 {n} · {name}')

LX = 1360   # label column right of the drawings
def fib(look, labels=(), k='繊維（模式図）', **kw): return WS('fibers', k, look=look, labels=list(labels), **kw)
def comp(**kw): return WS('fibers', '繊維の長さ（模式図）', look='compare', **kw)
def mesh(labels=(), **kw): return WS('fibers', '光にかざした和紙（模式図）', look='mesh', labels=list(labels), **kw)
def bark(step, labels=(), **kw): return WS('bark', '楮の皮（模式図）', step=step, labels=list(labels), **kw)
def vat(kind='nagashi', labels=(), k=None, **kw): return WS('vat', k or ('流し漉き（模式図）' if kind == 'nagashi' else '溜め漉き（模式図）' if kind == 'tame' else '漉き舟と簀桁（模式図）'), kind=kind, labels=list(labels), **kw)
def cell(acid=0, labels=(), **kw): return WS('chain', '紙が傷む仕組み（模式図）', acid=acid, labels=list(labels), **kw)
def sheet(side='front', labels=(), k='戸籍の断片（模式図）', **kw): return WS('sheet', k, side=side, frag=1, labels=list(labels), **kw)
def plant(cut=0, labels=(), **kw): return WS('plant', '楮（模式図）', cut=cut, labels=list(labels), **kw)
def repair(labels=(), **kw): return WS('repair', '和紙による修復（模式図）', labels=list(labels), **kw)
def board(labels=(), **kw): return WS('board', '板干し（模式図）', labels=list(labels), **kw)

PROC = [{'label': '刈る\n蒸す', 'col': '#7A8C5A'}, {'label': 'はぐ\n削る', 'col': '#4A3A2A'}, {'label': 'さらす\n煮る', 'col': '#F6F0E2'}, {'label': '選ぶ\nたたく', 'col': '#E8DCC4'}, {'label': '漉く\n干す', 'col': '#FFF7E2'}]
def proc(hi=None, **kw): return AZ('chain', '手漉きの工程（主なもの）', steps=PROC, hi=hi, dt=.22, **kw)
RAW3 = [{'label': '楮', 'sub': 'クワの仲間', 'col': '#F6F0E2'}, {'label': '三椏', 'sub': '木の皮', 'col': '#E8DCC4'}, {'label': '雁皮', 'sub': '木の皮', 'col': '#D9C9A3'}]
def raw3(hi=None, **kw): return AZ('chain', '和紙の主な原料', steps=RAW3, hi=hi, dt=.3, **kw)
TH4 = [{'k': '説 1', 'name': '長い\n繊維'}, {'k': '説 2', 'name': '流し\n漉き'}, {'k': '説 3', 'name': '酸を\n残さない'}, {'k': '説 4', 'name': '倉に\n守られた'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
FLOW = [{'label': '長い繊維', 'col': '#F6F0E2'}, {'label': '酸を残さず\n煮る', 'col': '#8FE0E2'}, {'label': 'ていねいに\n漉く', 'col': '#E8DCC4'}, {'label': '裏も使われ\n倉へ', 'col': '#C8A24E'}]
def flow(hi=None, **kw): return AZ('chain', '1つの道筋として見ると', steps=FLOW, hi=hi, dt=.3, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E105 = ev(105, '蔡倫が製法を改める', '105年（後漢）', 1); E610 = ev(610, '日本書紀に紙作りの記事', '610年', -1); E702 = ev(702, '戸籍の紙', '702年', 1)
E927 = ev(927, '延喜式', '927年', -1); E1000 = ev(1000, '源氏物語のころ', '戸籍の約300年後', -1); E2014 = ev(2014, '無形文化遺産', 'ユネスコ · 2014年', -1)
def ptl(evs, **kw): return TL('紙の歩み', [0, 2050], 200, list(evs), **kw)
def ntl(evs, **kw): return TL('奈良時代のはじめ', [695, 715], 5, list(evs), **kw)
ACID = {'from': 1880, 'to': 1990, 'label': '酸性に傾く本の紙（1800年代の終わり〜1980年代ごろ）', 'hi': True}
def atl(evs=(), **kw): return TL('本の紙の歩み', [1800, 2030], 20, list(evs), spans=[ACID], **kw)
UNE3 = [('本美濃紙', '岐阜県 美濃市'), ('細川紙', '埼玉県 小川町・東秩父村'), ('石州半紙', '島根県 浜田市三隅町')]
def une(hi=False, k='ユネスコ無形文化遺産（2014年）· 原料は楮だけ'): return ROWS(k, [(a, b, 1) if hi else (a, b) for a, b in UNE3])
BG_SH = B('shosoin', SHOSOIN, 1400); BG_NARA = B('nara', None, 1100)
ST_ALBUM = '1870年代の写真'
ST_BURN = '二月堂焼経 · 744年ごろ（奈良時代の紙）'; ST_HYAKU = '百万塔と陀羅尼 · 764〜770年ごろ'; ST_KEGON = '華厳経（千部経）· 12世紀'; ST_LOTUS = '法華経 · 1667年ごろ'
ST_TANG = '唐の写経「霊飛経」· 738年ごろ'; ST_DUN = '敦煌の版画 · 947年'; ST_SHADOW = '歌麿 · 障子の影 · 1790年代'; ST_GARMENT = '紙の衣（紙衣）· 19世紀'
ST_ORIGATA = '折形の手本 · 1697年'; ST_ASAKUSA = '広重 · 浅草金龍山 · 1856年'; ST_UMB = '春章 · 傘の下の美人 · 18世紀後半'; ST_MURA = '政信 · 紫式部（見立て）· 1710年ごろ'
ST_MURA2 = '芳年 · 石山寺の紫式部 · 1892年ごろ'; ST_GENJI = '源氏物語の場面と詞書 · 17世紀初め'; ST_LETTER = '春信 · 手紙を書く娘 · 18世紀'; ST_CALLIG = '俊満 · 書をしたためる女 · 1793年'
ST_TENARAI = '池田蕉園「手習」· 1909年'; ST_MYOE = '明恵の仮名消息 · 13世紀前半'; ST_WASH = 'スチュアート · ワシントン · 1795年'; ST_NOVA = 'コラールト「新発明」本の印刷 · 1600年ごろ'
ST_KOZO = '岳亭 · 書をしたためる公家 · 1830年ごろ'; ST_READ = '歌麿 · 手紙を読む女 · 1790年代'; ST_YORO = '北斎 · 美濃の養老の滝 · 1833年ごろ'; ST_CORD = '北斎 · 元結（紙の紐）づくり · 19世紀'
ST_BLEACH = '北斎 · 玉川で布をさらす · 19世紀'

S = [
 # はじめに (1-17)
 PF('burnedsutra', 1.0, .7, stamp=ST_BURN, text=T('1300年前の紙が', 'なぜ今も読めるのか')),
 P('shosoin', SHOSOIN, (1500, 1050), text=T('奈良・正倉院', '702年の戸籍の紙')),
 sheet(labels=[LB('村ごとに', LX, 400), LB('家族の名前と年齢', LX, 470, hi=1)], sx=360),
 sheet(labels=[LB('1300年あまり', LX, 400, hi=1, s=48), LB('墨の文字を目で追える', LX, 480)], sx=360),
 PF('novarep', .95, .8, stamp=ST_NOVA, text=T('世界の図書館の', '長い悩み')),
 atl(),
 cell(acid=1, labels=[LB('ページが弱り', 1360, 400), LB('手に取れない本も', 1360, 470, hi=1)]),
 CARD('紙は', '時間とともに傷むもの。'),
 PF('readletter', 1.0, .85, stamp=ST_READ, text=T('多くの人が', 'そう考えている')),
 PF('myoe', 1.0, .8, stamp=ST_MYOE, text=T('日本の古い紙は', '思い込みを揺さぶる')),
 MAP(EA, places=[PL(LUOYANG, '中国', -1), PL(NARA, '奈良', 1, col='gold')], routes=[RT(LUOYANG, NARA, None, col='gold', dashed=1, t=.3, wd=3)], note='紙を作る技は大陸から伝わった'),
 TL('紙の歩み', [580, 760], 20, [E610, hi_(E702)], spans=[{'from': 610, 'to': 702, 'label': '100年もたたないうちに', 'hi': True}]),
 CARD('なぜ、', 'そんなことができたのか。'),
 PF('kegon', 1.0, .78, stamp=ST_KEGON, text=T('和紙はなぜ', '長い時間を越えて残るのか')),
 CARD('少し長い話になる。', bg=B('kegon', None, 3000, .3)),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。', bg=B('kegon', None, 3000, .3)),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 紙という発明 (18-46)
 CH('01', '紙という発明', '紙はどこから来たのか', B('tangsutra', None, 1100, .4)),
 MAP(EA, places=[PL(LUOYANG, '洛陽（後漢の都）', -1, col='gold')], note='紙を形にしたのは中国'),
 ptl([hi_(E105)]),
 fib('neri', [LB('植物の繊維を水でほぐし', LX, 400), LB('薄く広げて乾かす', LX, 470, hi=1)]),
 mesh([LB('この仕組みは', LX, 400), LB('今も世界中で変わらない', LX, 470, hi=1)]),
 ptl([E105, hi_(E610)]),
 MAP({'c': [37.3, 129.5], 'w': 17}, places=[PL(KOGURYO, '高句麗', -1), PL(NARA, '飛鳥・奈良', 1, col='gold')], routes=[RT(KOGURYO, NARA, '曇徴', col='gold', t=.4, wd=4, lx=-80, ly=-40)], note='絵の具と紙と墨を作ることができた（日本書紀）'),
 MAP(KOREA, places=[PL(KAYA, '朝鮮半島', -1), PL(NARA, '日本', 1, col='gold')], routes=[RT(KAYA, NARA, None, col='cream', dashed=1, t=.3, wd=3)], note='それより前に海を渡ってきた人々がもたらした（一般的な見方）'),
 PF('lotus', 1.0, .8, stamp=ST_LOTUS, text=T('経や国の書類が増え', '紙は欠かせないものに')),
 PF('hyakumanto', 1.0, .85, stamp=ST_HYAKU, text=T('紙を漉けるかどうかは', '国の仕組みを支える力')),
 raw3(),
 raw3(hi=[0]),
 bark('white', [LB('白い内側の皮を使う', 260, 760, hi=1), LB('繊維はおよそ1センチ', 260, 830)]),
 plant(labels=[LB('畑で育て', LX, 400), LB('毎年のように刈り取る', LX, 470, hi=1)]),
 CARD('長い繊維は、', '扱いやすい素材ではない。'),
 fib('clump', [LB('水の中でからまり', LX, 400), LB('団子のように固まる', LX, 470, hi=1)]),
 fib('neri', [LB('均一に薄く広げるには', LX, 400), LB('性質を知り尽くした手', LX, 470, hi=1)]),
 P('mino', MINO, (1700, 1350), text=T('世界は', 'この紙をどう見てきたのか')),
 ptl([E105, E610, E702, hi_(E2014)]),
 CARD('パリで開かれた', '政府間委員会で決定。', kicker='2014年 · ユネスコ'),
 MAP(JAPAN, places=[PL(MINO, '本美濃紙', -1, col='gold', sub='岐阜'), PL(OGAWA, '細川紙', 1, col='gold', sub='埼玉'), PL(MISUMI, '石州半紙', -1, col='gold', sub='島根')]),
 une(hi=True),
 repair([LB('海外でも', LX - 120, 380), LB('欠かせない道具', LX - 120, 450, hi=1)]),
 repair([LB('アメリカ国立公文書館', LX - 120, 380, sub='2025年の報道'), LB('古い文書の修復に和紙', LX - 120, 490, hi=1)]),
 CARD('ルーブル美術館や', '大英博物館でも。', kicker='文化財の修復に和紙（報道）', bg=B('origata', None, 2400, .3)),
 PF('washington', .95, .7, stamp=ST_WASH, text=T('初代大統領の議会あての手紙も', 'ごく薄い和紙で補われた')),
 repair(peel=1, plab='でんぷんの糊', labels=[LB('日本から取り寄せた', LX - 120, 380), LB('でんぷんの粉で糊を作る', LX - 120, 450, hi=1)]),
 PF('origata', 1.0, .8, stamp=ST_ORIGATA, text=T('世界の紙を守る裏方に', '日本の紙')),
 P('nara', None, (1100, 950), text=T('その長もちする紙は', 'いつからこの国に')),
 # 02 702年の戸籍 (47-75)
 CH('02', '702年の戸籍', '大宝2年の紙', BG_SH),
 ntl([hi_(ev(701, '大宝律令', '701年', -1)), ev(702, '戸籍', '702年（大宝2年）', 1), hi_(ev(710, '平城京へ', '710年', -1))]),
 sheet(labels=[LB('国は人々を', LX, 400), LB('戸籍に書き上げた', LX, 470, hi=1)], sx=360),
 MAP(WJ, places=[PL(MINO_P, '美濃の国', 1, col='gold'), PL(CHIKUZEN, '筑前', -1, col='gold'), PL(BUZEN, '豊前', 1, col='gold'), PL(NARA, '奈良（正倉院）', 1)], note='正倉院に伝わる702年の戸籍（断片）'),
 sheet(labels=[LB('切れ切れの', LX, 400), LB('断片として残る', LX, 470, hi=1)], sx=360),
 sheet(labels=[LB('今に残る戸籍として', LX, 400), LB('最も古い', LX, 470, hi=1, s=48)], sx=360),
 CARD('書き方にも', '違いがある。', bg=BG_SH),
 THEO('702年の戸籍 · 2つの書式', [{'k': '美濃', 'name': '美濃の\n戸籍'}, {'k': '九州', 'name': '筑前・豊前の\n戸籍'}], hi=[0, 1]),
 THEO('702年の戸籍 · 2つの書式', [{'k': '美濃', 'name': '美濃の\n戸籍'}, {'k': '九州', 'name': '筑前・豊前の\n戸籍'}], hi=[0, 1], note='同じ年、同じ目的で、書き方まで違った'),
 sheet(hi=[6, 20], labels=[LB('およそ43行', LX, 400, hi=1, s=48), LB('1つの家の記録', LX, 480)], sx=360, k='筑前の国の戸籍（模式図）'),
 sheet(hi=[6, 20], labels=[LB('27人の名前', LX, 400, hi=1, s=48), LB('受け取る田の広さまで', LX, 480)], sx=360, k='筑前の国の戸籍（模式図）'),
 PF('st_farm', 1.0, .85, stamp=ST_ALBUM, text=T('父の名、母の名', '子や孫の名と年齢')),
 PF('st_village', 1.0, .85, stamp=ST_ALBUM, text=T('1300年前の村の', '顔ぶれがそのまま')),
 CARD('大きな出来事ではない、', 'ごく小さな家族の記録。', bg=B('st_village', None, 2400, .3)),
 MAP(MINOV, places=[PL(MINO, '美濃市', 1, col='gold')], regions=[{'at': [35.55, 136.85], 'rx': .8, 'ry': .55, 'label': '美濃の国（目安）', 'col': 'gold', 'ly': -110}], note='美濃の戸籍の紙は美濃で漉かれたとされる'),
 P('mino', MINO, (2200, 1800), text=T('国の観光向けの解説', '現存する日本最古の紙')),
 ptl([hi_(E702)]),
 ptl([E702, hi_(E1000)]),
 PF('murasaki', 1.0, .8, stamp=ST_MURA, text=T('紫式部が筆をとったとき', 'この紙はすでに300年')),
 CARD('選び抜かれた', '宝物の紙ではない。', bg=BG_SH),
 sheet(labels=[LB('役人が村の家族を', LX, 400), LB('書き留めた仕事の紙', LX, 470, hi=1)], sx=360),
 CARD('特別な1枚ではなく、', '日常の紙が時を越えた。', bg=BG_SH),
 PF('genji', 1.0, .8, stamp=ST_GENJI, text=T('その後', '紙作りはさらに磨かれる')),
 PF('kegon', .8, .65, stamp=ST_KEGON, text=T('平安時代の都に紙屋院', '色とりどりの紙も')),
 ptl([E702, hi_(E927)]),
 PF('st_street1', 1.0, .85, stamp=ST_ALBUM, text=T('紙は都の役所を出て', '暮らしの隅々へ')),
 PF('letter', 1.0, .8, stamp=ST_LETTER, text=T('手紙や帳面だけでなく', '')),
 PF('shadows', 1.0, .85, stamp=ST_SHADOW, text=T('障子やふすま', '傘や提灯、扇にも')),
 PF('asakusa', 1.0, .85, stamp=ST_ASAKUSA, text=T('その紙は', 'どうやって漉かれたのか')),
 # 03 水と簀と粘り (76-107)
 CH('03', '水と簀と粘り', '手漉きの工程', B('yoro', None, 1400, .4)),
 PF('st_valley', 1.0, .85, stamp=ST_ALBUM, text=T('仕事は', '冬に始まる')),
 proc(hi=0),
 bark('scrape', [LB('熱いうちに皮をはぎ', 260, 760), LB('黒い皮を削り落とす', 260, 830, hi=1)]),
 bark('white', [LB('残るのは', 260, 760), LB('白く柔らかい内側の皮', 260, 830, hi=1)]),
 proc(hi=2),
 PF('bleach', 1.0, .85, stamp=ST_BLEACH, text=T('冷たい川にひたし', '日にあてて白く')),
 AZ('chain', '煮る', steps=[{'label': '草木の灰', 'col': '#8A8478'}, {'label': 'アルカリ\nの液', 'col': '#8FE0E2'}, {'label': '皮を煮る', 'col': '#F6F0E2'}], hi=[2], dt=.3, note='繊維のまわりの余分なものを溶かし出す'),
 proc(hi=3),
 bark('spots', [LB('小さな傷や汚れの粒を', 260, 760), LB('指先で取り除く', 260, 830, hi=1)]),
 bark('spots', [LB('ちり取り', 260, 760, hi=1, s=48), LB('冷たい水に手をつけたまま', 260, 840)]),
 fib('beat', [LB('台の上で', LX, 400), LB('棒でたたいてほぐす', LX, 470, hi=1)], k='たたいてほぐす（模式図）'),
 fib('over', [LB('切りすぎては', LX, 400), LB('いけない', LX, 470, hi=1)], k='たたきすぎた繊維（模式図）'),
 fib('neri', [LB('長さを残したまま', LX, 400), LB('1本ずつばらばらに', LX, 470, hi=1)]),
 vat('still', vlab='漉き舟（水槽）'),
 fib('clump', [LB('そこに加えるのが', LX, 400), LB('ネリ', LX, 470, hi=1, s=56)], k='ネリを加える前（模式図）'),
 CARD('トロロアオイの根から、', 'とろりとした粘り。', kicker='ネリ'),
 fib('neri', [LB('固まらず', LX, 400), LB('均一に漂う', LX, 470, hi=1)], k='ネリを加えたあと（模式図）'),
 CARD('ネリの粘りは、', '水が温かいと弱まりやすい。', kicker='ネリ'),
 PF('st_terrace', 1.0, .85, stamp=ST_ALBUM, text=T('紙漉きは', '寒い季節の仕事')),
 CARD('かじかむ手で冷たい水を。', '冬の作業が紙の質を支えた。', bg=B('st_terrace', None, 2400, .3)),
 vat('nagashi', [LB('簀桁で', LX + 60, 320), LB('液をすくい上げる', LX + 60, 390, hi=1)], k='漉き舟と簀桁（模式図）'),
 vat('nagashi', [LB('前後に揺すり', LX + 60, 320), LB('何度も汲んでは流す', LX + 60, 390, hi=1)], fling=1, k='漉き舟と簀桁（模式図）'),
 vat('nagashi', [LB('美濃では', LX + 60, 320), LB('横にも揺する', LX + 60, 390, hi=1)], side=1, k='漉き舟と簀桁（模式図）'),
 board([LB('重ねて水を絞り', 1000, 400), LB('板に1枚ずつ貼って乾かす', 1000, 470, hi=1)]),
 board([LB('ほこりや日差しにも', 1000, 400), LB('気を配る', 1000, 470, hi=1)]),
 proc(hi=[0, 1, 2, 3, 4], note='どれか1つ欠けても、あの紙にはならない'),
 bark('spots', [LB('削り残せば', 260, 760), LB('紙に黒い点', 260, 830, hi=1)]),
 fib('clump', [LB('煮方が足りなければ', LX, 400), LB('ほぐれない', LX, 470, hi=1)]),
 fib('over', [LB('たたきすぎれば', LX, 400), LB('繊維が短くなる', LX, 470, hi=1)], k='たたきすぎた繊維（模式図）'),
 AZ('chain', '刈る。はぐ。削る。さらす。煮る。選ぶ。たたく。漉く。干す。', steps=PROC, hi=[0, 1, 2, 3, 4], dt=.4),
 PF('papercord', 1.0, .85, stamp=ST_CORD, text=T('1人の人間が', '一代で思いつけたのか')),
 # 04 顕微鏡の目 (108-127)
 CH('04', '顕微鏡の目', '科学が見た紙', B('burnedsutra', None, 2400, .4)),
 comp(la='楮の繊維', sa='繊維の形で原料が分かる', lb='ほかの植物の繊維', sb='形が違う'),
 PF('dunhuang', 1.0, .8, stamp=ST_DUN, text=T('敦煌の古い紙の調査', 'ある時期から楮が麻に')),
 PF('tangsutra', .9, .7, stamp=ST_TANG, text=T('1枚の紙が', '時代の事情を語り出す')),
 mesh([LB('細い繊維が', LX, 400), LB('網の目のように重なる', LX, 470, hi=1)]),
 mesh([LB('重なり方から', LX, 400), LB('漉き方の手がかり', LX, 470, hi=1)]),
 P('shosoin', SHOSOIN, (1300, 1000), text=T('正倉院の宝物', '科学的な調査が最も進む')),
 CARD('素材を壊さずに', '調べる手法。', bg=BG_SH),
 CARD('紙が傷む仕組みも', '分かってきた。'),
 cell(labels=[LB('紙の主な成分', 1360, 400), LB('セルロース', 1360, 470, hi=1, s=48)]),
 cell(acid=1, labels=[LB('酸が残ると', 1360, 400), LB('少しずつ切られる', 1360, 470, hi=1)]),
 atl([hi_(ev(1900, '硫酸アルミニウム', '大きな原因の1つ', 1))]),
 cell(acid=1, clab='にじみ止めを定着させる薬剤', labels=[LB('インクのにじみ止め', 1360, 400), LB('定着させる薬剤', 1360, 470, hi=1)]),
 CARD('紙は、自分を弱らせるものを', '自分の中に抱えていた。'),
 CARD('ただし、', '研究者には慎重な声も。'),
 TL('紙漉きの技の記録', [600, 2050], 200, [E702, hi_(ev(1700, '今に残る技', '江戸時代より後', 1))], spans=[{'from': 1603, 'to': 1868, 'label': '江戸時代', 'hi': True}]),
 CARD('今の工程から古代を推し量るには', '気をつけなければならない。', fs=60),
 CARD('ここから', '1つの問いが立ち上がる。', bg=BG_SH),
 sheet(labels=[LB('702年の紙は', LX, 400), LB('なぜ1300年を越えたのか', LX, 470, hi=1)], sx=360),
 th4(),
 # 05 長い繊維の説 (128-150)
 CH('05', '長い繊維の説', '説 1', B('kozoshi', None, 2200, .4)),
 comp(),
 comp(),
 mesh([LB('深くからみ合い', LX, 400), LB('薄くても破れにくい', LX, 470, hi=1)]),
 ROWS('国際図書館連盟の資料保存の手引き', [('楮の繊維が長い', '強さとしなやかさの理由', 1)]),
 repair(peel=1, labels=[LB('水を含ませるだけで', LX - 120, 380), LB('きれいにはがせる', LX - 120, 450, hi=1)]),
 repair(peel=1, labels=[LB('直した跡を', LX - 120, 380), LB('元に戻せる', LX - 120, 450, hi=1)]),
 PF('bleach', .8, .65, stamp=ST_BLEACH, text=T('情景を', '思い浮かべてみたい')),
 PF('bleach', .7, .55, stamp=ST_BLEACH, text=T('冬の朝の川べり', '白い皮を流れにひたす')),
 bark('white', [LB('水に揺れる', 260, 760), LB('白い帯', 260, 830, hi=1)]),
 CARD('その手の赤さを、', '子どもはやがて自分の手で知る。', bg=B('bleach', None, 1800, .3)),
 plant(cut=1),
 plant(cut=1, labels=[LB('冬ごとに刈って', LX, 400), LB('皮をはぐ', LX, 470, hi=1)]),
 CARD('暮らしの繰り返しが、', '長い繊維を送り続けた。', bg=B('st_farm', None, 2400, .3)),
 PF('st_shop', 1.0, .85, stamp=ST_ALBUM, text=T('江戸の商家の言い伝え', '帳簿を井戸に投げ込む')),
 CARD('引き上げて乾かせば、', 'また読めた。', kicker='言い伝え', bg=B('st_shop', None, 2400, .3)),
 CARD('和紙は水に強い紙だと', '信じられていた。', kicker='話の真偽はともかく'),
 WEAK(1, '長い繊維'),
 MAP(KOREA, places=[PL(KAYA, '朝鮮半島', -1, col='gold'), PL(NARA, '日本', 1, col='gold')], note='楮を紙の原料にするのは日本だけではない'),
 MAP(KOREA, places=[PL(KAYA, '朝鮮半島の紙にも楮', -1, col='gold')]),
 sheet(labels=[LB('何の植物から', LX, 400), LB('言い切れる資料は少ない', LX, 470, hi=1)], sx=360),
 comp(la='楮', sa='木の皮', lb='麻', sb='古代には麻の紙もあったとされる'),
 CARD('原料だけで1300年は', '説明し切れない。'),
 # 06 流し漉きの説 (151-176)
 CH('06', '流し漉きの説', '説 2', B('yoro', None, 1400, .4)),
 vat('tame', [LB('液をためて', LX + 60, 320), LB('水が落ちるのを待つ', LX + 60, 390, hi=1)]),
 vat('tame', [LB('溜め漉き', LX + 60, 320, hi=1, s=56)]),
 vat('nagashi', [LB('何度も汲んで揺すり', LX + 60, 320), LB('余った水を流し捨てる', LX + 60, 390, hi=1)], fling=1),
 mesh([LB('繊維を薄く', LX, 400), LB('何層にも重ねる', LX, 470, hi=1)], layers=6, grow=1),
 mesh([LB('揺するたびにからみ合い', LX, 400), LB('薄くて丈夫な紙', LX, 470, hi=1)]),
 TL('流し漉きの形が整う（とされる時期）', [600, 1300], 100, [E702], spans=[{'from': 710, 'to': 1185, 'label': '奈良時代〜平安時代', 'hi': True}]),
 MAP(EA, places=[PL(LUOYANG, '大陸の漉き方', -1), PL(NARA, '日本流に', 1, col='gold')], routes=[RT(LUOYANG, NARA, None, col='gold', t=.3, wd=3)]),
 CARD('そう考える', '見方である。'),
 vat('nagashi', [LB('情景を', LX + 60, 320), LB('思い浮かべてみたい', LX + 60, 390, hi=1)], k='漉き舟と簀桁（模式図）'),
 vat('nagashi', [LB('前へ後ろへ', LX + 60, 320), LB('一定の調子で', LX + 60, 390, hi=1)], fling=1, k='漉き舟と簀桁（模式図）'),
 vat('nagashi', [LB('揺する回数と水の重さを', LX - 30, 320), LB('体で覚える', LX - 30, 390, hi=1)], k='漉き舟と簀桁（模式図）'),
 CARD('言葉にできない加減は、', 'そばで見て盗むほかない。', bg=B('yoro', None, 1400, .3)),
 mesh([LB('弟子の漉いた紙を', LX, 400), LB('光にかざす', LX, 470, hi=1)], uneven=1),
 mesh([LB('厚いところと薄いところ', LX, 400), LB('まだらに浮かぶ', LX, 470, hi=1)], uneven=1),
 vat('nagashi', [LB('もう一度', LX + 60, 320), LB('簀桁を手に', LX + 60, 390, hi=1)], k='漉き舟と簀桁（模式図）'),
 mesh([LB('幾度となく繰り返し', LX, 400), LB('厚みがそろっていく', LX, 470, hi=1)]),
 WEAK(2, '流し漉き'),
 TL('分かっていないこと', [300, 2050], 200, [hi_(ev(702, '流し漉きはもう使われていた？', '702年', 1))]),
 CARD('ネリがいつから使われたのか、', 'はっきりした記録はない。', fs=60),
 ptl([E105, hi_(E927)], note='延喜式の工程は、中国の古い作り方とほとんど変わらないとする研究もある'),
 TL('紙漉きの技の記録', [600, 2050], 200, [E702, hi_(ev(1700, '今に残る技', '江戸時代より後', 1))], spans=[{'from': 1603, 'to': 1868, 'label': '江戸時代', 'hi': True}]),
 CARD('古代の紙の漉き方は、', '推し量るしかない。'),
 PF('washington', .7, .55, stamp=ST_WASH, text=T('海の向こうの保存の現場', '和紙との付き合いは長い')),
 TL('アメリカ国立公文書館と和紙（報道）', [1880, 2030], 10, [hi_(ev(1905, '文書を守るために日本の紙', '20世紀の初め', 1))]),
 TL('アメリカ国立公文書館と和紙（報道）', [1880, 2030], 10, [ev(1905, '文書を守るために日本の紙', '20世紀の初め', 1), hi_(ev(1985, '修復に欠かせない材料', '1980年代', -1))]),
 # 07 酸を残さない説 (177-197)
 CH('07', '酸を残さない説', '説 3', B('novarep', None, 2400, .35)),
 AZ('chain', '近代の紙の多く', steps=[{'label': '木材', 'col': '#8E6E3E'}, {'label': '薬品で\n処理', 'col': '#B9B4A8'}, {'label': 'にじみ止め\nの薬剤', 'col': '#E0604E'}], hi=[2], dt=.3),
 cell(acid=1, labels=[LB('残った酸が', 1360, 400), LB('内側から弱らせる', 1360, 470, hi=1)]),
 AZ('chain', '昔ながらの和紙', steps=[{'label': '灰汁', 'col': '#8A8478'}, {'label': 'アルカリの液\nで煮る', 'col': '#8FE0E2'}, {'label': '水と粘りで\n漉く', 'col': '#F6F0E2'}], hi=[0, 1], dt=.3),
 AZ('chain', '昔ながらの和紙', steps=[{'label': '灰汁', 'col': '#8A8478'}, {'label': 'アルカリの液\nで煮る', 'col': '#8FE0E2'}, {'label': '水と粘りで\n漉く', 'col': '#F6F0E2'}], hi=[2], dt=.3, note='酸性に傾ける薬剤を加えない'),
 cell(alk=1, labels=[LB('傷めるものを', 1360, 400), LB('最初から抱えていない', 1360, 470, hi=1)]),
 PF('st_farm', .8, .65, stamp=ST_ALBUM, text=T('情景を', '思い浮かべてみたい')),
 AZ('chain', '灰汁をとる', steps=[{'label': '囲炉裏\nの灰', 'col': '#8A8478'}, {'label': '湯を\n注ぐ', 'col': '#8FE0E2'}, {'label': '上澄みを\n鍋へ', 'col': '#C8D8D0'}], hi=[0, 1, 2], dt=.35),
 bark('white', [LB('その液に', 260, 760), LB('楮の皮を沈める', 260, 830, hi=1)]),
 CARD('燃え残りの灰まで使う暮らしが、', '紙の寿命を支えたのかもしれない。', fs=60, bg=B('st_farm', None, 2400, .3)),
 CARD('特別な薬は', '要らなかった。'),
 AZ('chain', '身の回りにあるもの', steps=[{'label': '台所の\n灰', 'col': '#8A8478'}, {'label': '川の\n水', 'col': '#8FE0E2'}, {'label': '畑の\n楮', 'col': '#F6F0E2'}], hi=[0, 1, 2], dt=.35),
 CARD('それが結果として、', '紙を傷めない作り方に。'),
 atl([hi_(ev(1960, '修復の材料に和紙', '酸性紙に悩んだ時代', -1))]),
 repair([LB('貼る紙が', LX - 120, 380), LB('新たな傷みの原因に', LX - 120, 450, hi=1), LB('なってはならない', LX - 120, 510, hi=1)]),
 repair([LB('酸を持ち込まない紙', LX - 120, 380, hi=1), LB('修復の現場で選ばれる理由', LX - 120, 450)]),
 WEAK(3, '酸を残さない'),
 CARD('酸を残さないことは条件の1つ。', '1300年の保証ではない。', fs=60),
 CARD('湿気や虫やカビに', '傷められた和紙も数え切れない。', fs=60),
 sheet(labels=[LB('どんな液で煮られたか', LX, 400), LB('確かめた記録は乏しい', LX, 470, hi=1)], sx=360),
 CARD('今の作り方を、', 'そのまま古代に重ねられない。'),
 # 08 倉に守られた説 (198-237)
 CH('08', '倉に守られた説', '説 4', BG_SH),
 CARD('意外な', '事実がある。', bg=BG_SH),
 TL('戸籍のその後', [695, 760], 5, [E702, hi_(ev(732, '保管の期限', '30年ほど', -1))], spans=[{'from': 702, 'to': 732, 'label': '30年ほど保管', 'hi': True}]),
 sheet('flip', [LB('期限が過ぎると', LX, 400), LB('裏が写経所の帳簿に', LX, 470, hi=1)], sx=360),
 sheet('back', [LB('筑前の戸籍の裏', LX, 400), LB('749年の写経の帳簿', LX, 470, hi=1)], sx=360),
 sheet('back', [LB('豊前の戸籍の裏も', LX, 400), LB('写経所の帳簿', LX, 470, hi=1)], sx=360),
 CARD('戸籍は、戸籍として', '残ったのではない。', bg=BG_SH),
 P('shosoin', SHOSOIN, (1800, 1300), text=T('写経所の書類として', '東大寺の倉から正倉院へ')),
 sheet('flip', [LB('裏まで使い切られ', LX, 400), LB('表の戸籍も残った', LX, 470, hi=1)], sx=360),
 PF('kozoshi', 1.0, .85, stamp=ST_KOZO, text=T('情景を', '思い浮かべてみたい')),
 sheet('flip', [LB('戸籍を裏返し', LX, 400), LB('紙の枚数や経の巻数を', LX, 470, hi=1)], sx=360),
 sheet('front', [LB('表に並ぶ村人の名前は', LX, 400), LB('気にも留めていない', LX, 470, hi=1)], sx=360),
 CARD('何気ない使い回しが、', '村の家族の名を届けた。', bg=BG_SH),
 P('shosoin', SHOSOIN, (1100, 850), text=T('正倉院', '多くの宝物を同じ倉で')),
 CARD('人の出入りを厳しく限り、', 'むやみに扉を開けない。', bg=BG_SH),
 P('shosoin', SHOSOIN, (900, 700), text=T('紙にとっても', '穏やかな居場所に')),
 sheet('back', [LB('裏の帳簿があったから', LX, 400), LB('大切な記録として扱われた', LX, 470, hi=1)], sx=360),
 sheet('flip', [LB('表と裏', LX, 400, hi=1, s=48), LB('2つの役目を背負った1枚', LX, 480)], sx=360),
 WEAK(4, '倉に守られた'),
 CARD('守られ方だけでは、', '崩れなかった理由は説明できない。', fs=60),
 CARD('もろい紙なら、', 'いずれ粉になっていたはず。'),
 P('nara', None, (1150, 1000), text=T('正倉院に入らなかった', '古い紙の多くは失われた')),
 CARD('残ったものだけで語れば、', '話が都合よく偏るおそれも。'),
 th4(),
 th4(hi=[0, 1]),
 th4(hi=[2, 3]),
 th4(note='どれもまだ、最後の一手を打てずにいる'),
 CARD('これらの説は、', '互いを打ち消し合わない。'),
 flow(hi=[0, 1, 2, 3]),
 flow(hi=[0, 1, 2, 3], note='いくつもの説が1つの道筋の中で重なり合う'),
 AZ('chain', '4つがそろった場所に', steps=[{'label': '原料', 'col': '#F6F0E2'}, {'label': '技', 'col': '#E8DCC4'}, {'label': '暮らし', 'col': '#8A8478'}, {'label': '倉', 'col': '#C8A24E'}], hi=[0, 1, 2, 3], dt=.3),
 CARD('4つがそろった場所にだけ、', '1300年を越える紙が残った？', bg=BG_SH),
 sheet(labels=[LB('手がかりは', LX, 400), LB('まだ多くが断片のまま', LX, 470, hi=1)], sx=360),
 CARD('どの紙がどの土地で、', 'どんな手順で漉かれたのか。'),
 CARD('残された紙は、', 'あまりに少ない。', bg=BG_SH),
 comp(la='新しい調べ方', sa='紙の見え方が変わる', lb='これまでの見方', sb='少しずつ書き換わる'),
 CARD('今日の通説が、', '明日には書き換えられることも。'),
 sheet(labels=[LB('なぜ1300年を越えて', LX, 400), LB('読めるのか', LX, 470, hi=1)], sx=360),
 CARD('諸説あり、', 'まだ解明されていない。', bg=BG_SH),
 CARD('これが今、', '誠実に言えることの全て。', bg=BG_SH),
 # 09 今も漉く人々 (238-280)
 CH('09', '今も漉く人々', '和紙のいま', B('mino', MINO, 2000, .45)),
 P('mino', MINO, (1700, 1300), text=T('岐阜県 美濃市', '本美濃紙')),
 P('ogawa', OGAWA, (1800, 1350), text=T('埼玉県 小川町と東秩父村', '細川紙')),
 P('misumi', None, (1120, 790), text=T('島根県 浜田市三隅町', '石州半紙')),
 proc(hi=[0, 1, 4], note='楮を育て、皮をはぎ、冬の水で漉く'),
 une(k='国の重要無形文化財'),
 ROWS('名乗るための条件', [('原料', '楮だけ', 1), ('道具と技法', '昔ながらのもの', 1)]),
 CARD('手間を省かないことが、', '技を守る決まりに。'),
 CARD('ただ、その道は', '平らではなかった。'),
 CARD('機械で作る紙が広まり、', '手漉きの工房は大きく減った。', fs=60),
 CARD('ネリの原料トロロアオイも、', '供給が細っている。', kicker='報告', fs=60),
 vat('nagashi', [LB('ネリの具合を毎朝確かめ', LX - 30, 320), LB('簀桁を揺する', LX - 30, 390, hi=1)], fling=1, k='漉き舟と簀桁（模式図）'),
 proc(hi=[0, 2, 3, 4]),
 ptl([hi_(E927), E2014], note='その骨格は、紙屋院の時代の記録と大きくは変わらないとされる'),
 AZ('chain', 'ごまかしがきかないもの', steps=[{'label': '長い\n繊維', 'col': '#F6F0E2'}, {'label': '冷たい\n水', 'col': '#8FE0E2'}, {'label': '人の\n手', 'col': '#C8A24E'}], hi=[0, 1, 2], dt=.35),
 repair([LB('海の向こうの修復の現場は', LX - 120, 380), LB('今も手漉きの紙を求める', LX - 120, 450, hi=1)]),
 PF('washington', .8, .6, stamp=ST_WASH, text=T('村の家族の名を伝えた紙と', 'ワシントンの手紙を補った紙')),
 P('mino', MINO, (1300, 1000), text=T('その流れは今朝も', 'どこかの工房の水の中で')),
 PF('shadows', .9, .75, stamp=ST_SHADOW, text=T('和紙は', '私たちのすぐそばに')),
 PF('origata', .85, .7, stamp=ST_ORIGATA, text=T('障子、ふすまの下張り', '祝い事ののし紙')),
 PF('shadows', .7, .55, stamp=ST_SHADOW, text=T('日が差し込む', '障子の明るさ')),
 PF('st_street1', .8, .65, stamp=ST_ALBUM, text=T('年の暮れに', '障子を張り替えた記憶')),
 CARD('古い紙を濡らしてはがし、', '桟を拭き、新しい紙を張る。', fs=60),
 CARD('張りたての白さに、', '部屋の空気まで改まる。', bg=B('shadows', None, 2000, .3)),
 mesh([LB('薄い1枚の向こうに', LX, 400), LB('1300年という時間', LX, 470, hi=1)]),
 bark('white', [LB('名も残らない職人たちが', 260, 760), LB('繊維を1本ずつ改めてきた', 260, 830, hi=1)]),
 CARD('その積み重ねの先に、', '今の私たちの暮らしがある。', bg=B('st_village', None, 2400, .3)),
 PF('letter', .8, .65, stamp=ST_LETTER, text=T('便箋やお祝いを包む紙', '手ざわりの柔らかさ')),
 mesh([LB('そのしなやかさは', LX, 400), LB('長い繊維のからみ合い', LX, 470, hi=1)]),
 P('nara', None, (1150, 1000), text=T('すごいと', '声高に言う必要はない')),
 CARD('紙1枚を受け継いできた事実に、', 'この国の歴史の厚みがある。', fs=60, bg=BG_SH),
 CARD('静かに思いを向けるだけで、', '十分なのだと思う。', bg=BG_SH),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0, 1]),
 th4('あなたはどの説？', hi=[2, 3]),
 COMMENT('あなたのお考えを', 'コメント欄でお聞かせください'),
 COMMENT('和紙の産地や障子張りの思い出を', '書いていただけるとありがたいです'),
 PF('shadows', .8, .65, stamp=ST_SHADOW, text=T('次に障子を張り替えるとき', '白い紙の奥に1300年')),
 CARD('博物館のガラスの向こうの', '遠い昔話ではない。'),
 PF('tenarai', .9, .75, stamp=ST_TENARAI, text=T('あなたの暮らしの中で', '今も息づく歴史')),
 COMMENT('高評価とチャンネル登録', '次の物語を紡ぐ力になります'),
 P('mino', MINO, (2200, 1700), text=T('これからも', 'この国の奥深い謎を')),
 CARD('それではまた、', '次の謎で。', bg=B('mino', MINO, 2000, .4)),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {18: '01', 47: '02', 76: '03', 108: '04', 128: '05', 151: '06', 177: '07', 198: '08', 238: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'washi'}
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
       'title': '千年もつ和紙の謎', 'title_en': 'Washi: Why Japanese Paper Lasts a Thousand Years', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・絵画・書・工芸・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館、シカゴ美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。浮世絵・絵画・写真・経典は参考の資料で、702年の戸籍そのものではありません',
                   '音声　VOICEVOX:青山龍星',
                   '繊維・楮の皮・漉き舟・セルロース・戸籍・修復の図は、台本をもとにした模式図です。色や形は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
