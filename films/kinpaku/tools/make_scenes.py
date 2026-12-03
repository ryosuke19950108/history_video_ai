#!/usr/bin/env python3
"""Scene assignment for 金沢と金箔 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(kinpaku is this film's addition: a gold leaf on washi, its translucency, the hair comparison, the area growth, the beating pack
and the starry ceiling, all schematics, not photographs; aizome (chain, shades) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art (gold screens, maki-e lacquer, Buddhist sculpture, the Chūsonji
sutra, Hiroshige's snow scenes, and Stillfried & Co.'s album of 1870s photographs). Wikimedia Commons refused downloads from this environment.
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon): GSI place-name search (msearch.gsi.go.jp) and the aerials themselves
CASTLE = [36.5650, 136.6595]; KCITY = [36.565, 136.680]; FUTA = [36.545, 136.787]; FCAM = [36.548, 136.775]
CHUSON = [38.9990, 141.1005]; KITORA = [34.4508, 135.8052]; HIGASHI = [36.5726, 136.6667]
KANAZAWA = [36.56, 136.65]; EDO = [35.68, 139.77]; KYOTO = [35.01, 135.77]; NARA = [34.45, 135.81]; HIRAIZUMI = [38.99, 141.11]
NIIGATA = [37.92, 139.04]; TOYAMA = [36.70, 137.21]; FUKUI = [36.06, 136.22]; NOTO = [37.15, 136.85]
GSI_KEYS = ('castle_z17', 'kanazawa_z14', 'futamata_z15', 'chuson_z17', 'kitora_z17', 'higashi_z16')
JA = {'Utagawa Hiroshige': '歌川広重', 'Ogata Kōrin': '尾形光琳', 'Tawaraya Sōtatsu': '俵屋宗達', 'Kano Sansetsu': '狩野山雪', 'Tosa Mitsumochi': '土佐光茂',
      'Igarashi Dōho': '五十嵐道甫', 'Igarashi Fujin 五十嵐不尽': '五十嵐不尽', 'Shibata Zeshin': '柴田是真', 'Raimund von Stillfried': 'シュティルフリート'}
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
JAPAN = {'c': [36.2, 136.0], 'w': 21}; HOKURIKU = {'c': [36.9, 137.2], 'w': 6.5}; SEA = {'c': [37.0, 138.0], 'w': 10}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), fb=None, **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), 'fb': fb, **kw}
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
def KP(mode, kicker=None, **kw): return {'layout': 'kinpaku', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name, big=False): return CARD('だが、', 'この説には大きな弱点がある。' if big else 'この説にも弱点がある。', kicker=f'説 {n} · {name}')

GOLD, BLACK, WOOD, PAPER, GREY = '#E0B860', '#1E1A17', '#6B5236', '#E6DCC6', '#9A948A'
LYE, SHIBU, EGG = '#8C7A5A', '#8A4A2A', '#E4DCBC'
LX = 1130   # label column right of the leaf schematic
def leaf(k='金箔（模式図）', **kw): return KP('leaf', k, **kw)
def stack(k='箔打ち（模式図）', **kw): return KP('stack', k, **kw)
BG_CASTLE = B('castle_z17', CASTLE, 1500); BG_BAMBOO = B('bamboo', None, 2000, .3); BG_SAKURA = B('sakura', None, 2000, .3)
ST_ALBUM = '1870年代の写真'; ST_KANBARA = '歌川広重「蒲原 夜之雪」· 1833〜34年ごろ'; ST_SNOW = '歌川広重「雪中美人図」· 1840〜50年代'
ST_BAMBOO = '金地の屏風「竹林図」· 17世紀後半'; ST_SAKURA = '金地の屏風「花見紅葉図」· 1630年代ごろ'; ST_POPPY = '土佐光茂「紅白芥子図屏風」· 17世紀初め'
ST_PLUM = '狩野山雪「老梅図」（もと襖絵）· 1646年'; ST_SUTRA = '中尊寺経（紺紙に金字）· 1175年ごろ'
PROC3 = [{'label': '澄工程', 'col': GOLD, 'sub': '金を薄い板に'}, {'label': '箔工程', 'col': '#F2D890', 'sub': '澄を箔に'}, {'label': '紙仕込み\n工程', 'col': PAPER, 'sub': '金を挟む紙'}]
def proc3(hi=None, **kw): return AZ('chain', '縁付金箔の3つの工程', steps=PROC3, hi=hi, **kw)
FIVE = [{'label': '合金を\n作る', 'col': '#D8A84E'}, {'label': '澄を\n打つ', 'col': GOLD}, {'label': '紙を\n仕込む', 'col': PAPER}, {'label': '箔を\n打つ', 'col': '#F2D890'}, {'label': '切り\n揃える', 'col': '#B08A4A'}]
def five(hi=None, **kw): return AZ('chain', 'どれか1つでも欠ければ', steps=FIVE, hi=hi, dt=.25, **kw)
PAPERS = [{'label': '雁皮の和紙\n（土を混ぜる）', 'col': PAPER}, {'label': '液に浸す', 'col': LYE}, {'label': '乾かす', 'col': '#C9B99A'}, {'label': '打って\n滑らかに', 'col': '#F0E8D6'}]
def papers(hi=None, **kw): return AZ('chain', '箔打紙の仕込み', steps=PAPERS, hi=hi, **kw)
LIQ = [{'label': '稲わらの灰汁', 'col': LYE}, {'label': '柿渋', 'col': SHIBU}, {'label': '卵白', 'col': EGG}]
TH4 = [{'k': '説 1', 'name': '紙が要'}, {'k': '説 2', 'name': '雪と湿気'}, {'k': '説 3', 'name': '加賀藩の\n保護'}, {'k': '説 4', 'name': '禁じられた\n時代'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
FLOW = [{'label': '藩が工芸を\n育てる', 'col': GOLD}, {'label': '紙の里が\n近くに', 'col': PAPER}, {'label': '湿った気候', 'col': '#7FA6B8'}, {'label': '手の記憶が\n残る', 'col': '#B08A4A'}]
def flow(hi=None, **kw): return AZ('chain', '1本の流れとして見ると', steps=FLOW, hi=hi, dt=.3, **kw)
def hist(ev=(), **kw): return TL('日本の金箔の歩み', [600, 2100], 100, [{'y': 700, 'label': 'キトラ古墳の星', 'sub': '7世紀末〜8世紀初め', 'side': 1}, {'y': 1124, 'label': '中尊寺金色堂', 'sub': '1124年', 'side': -1}, *ev], **kw)
def kaga(ev=(), spans=(), **kw): return TL('金沢の箔の歩み', [1500, 1900], 50, [{'y': 1593, 'label': '前田利家が金箔づくりを命じた記録', 'sub': '1593年', 'side': 1, 'hi': 1593 in kw.pop('hi', ())}, *ev], spans=list(spans), **kw)
BAN = {'from': 1696, 'to': 1864, 'label': '金沢では表立って打てない', 'hi': True}
E1696 = {'y': 1696, 'label': '江戸と京都以外での金箔づくりを禁止', 'sub': '1696年', 'side': -1}
E1808 = {'y': 1808, 'label': '金沢城二ノ丸御殿が焼失', 'sub': '1808年', 'side': 1}
E1864 = {'y': 1864, 'label': '藩の御用の箔に限り金沢で許可', 'sub': '1864年', 'side': -1}
E1868 = {'y': 1868, 'label': '明治', 'sub': '1868年', 'side': 1}
def hi_(e): return dict(e, hi=True)
J_KEY = [PL(KANAZAWA, '金沢', -1, col='gold'), PL(KYOTO, '京都', 1), PL(EDO, '江戸', 1)]
BAR99 = BARS('国内で作られる金箔', [{'label': '金沢', 'value': 99, 'text': '約99%', 'hi': True}, {'label': 'ほかの土地', 'value': 1, 'text': '約1%'}], max=115, note='金沢市の資料による')
UNESCO = [('建物の修理', ''), ('木工', ''), ('左官', ''), ('漆塗り', '')]

S = [
 # はじめに (1-22)
 stack(hammer=1, strikes=1, labels=[LB('金の板を叩き続けて', 1240, 380), LB('向こうが透けるほど薄く', 1240, 470, hi=1)]),
 CARD('そんなことが、', '本当にできるのだろうか。'),
 leaf(light=1, labels=[LB('光にかざすと', LX, 420, '向こう側がうっすらと青緑色に')]),
 leaf(light=1, labels=[LB('金色のはずの金が', LX, 420), LB('光を通してしまう', LX, 520, hi=1)]),
 CARD('およそ', '1万ぶんの1ミリ', kicker='金箔の厚さ', gold=1),
 KP('hair', '厚さをくらべると（模式図）'),
 leaf(float=1, breath=1, labels=[LB('指で触れれば', LX, 420, '指紋の跡に吸いつく'), LB('息を吹きかければ', LX, 560, '宙に舞う')]),
 P('bamboo', span=(2000, 1700), stamp=ST_BAMBOO, text=T('何百年も前から', 'この国の職人が作り続けてきた')),
 P('kanazawa_z14', KCITY, (14000, 11000), text=T('そのほぼ全てが', '今はたった1つの町で')),
 MAP(JAPAN, places=[PL(KANAZAWA, '石川県 金沢', -1, col='gold')], note='北陸の城下町'),
 BAR99,
 CARD('金の鉱山が、', 'あるわけでもない。', bg=B('kanazawa_z14', KCITY, 12000)),
 MAP(JAPAN, places=J_KEY, note='江戸や京都のような大都市でもない'),
 P('castle_z17', CASTLE, (1700, 1400), rings=[{'at': CASTLE, 'r': 90, 'label': '金沢城', 'side': 1, 'col': 'gold'}], text=T('北陸の城下町', 'なぜ箔打ちの技が集まったのか')),
 CARD('もう1つ、', '不思議なことがある。'),
 kaga(spans=[BAN]),
 CARD('禁じられていた町が、', 'なぜ国内のほぼ全てを？', fs=66),
 THEO('2つの謎', [{'k': '謎 1', 'name': '薄さを支える\nものの正体'}, {'k': '謎 2', 'name': '技が金沢に\n根づいた理由'}]),
 THEO('2つの謎', [{'k': '謎 1', 'name': '薄さを支える\nものの正体'}, {'k': '謎 2', 'name': '技が金沢に\n根づいた理由'}], hi=[0, 1]),
 P('castle_z17', CASTLE, (2000, 1700)),
 P('sakura', span=(2000, 1600), stamp=ST_SAKURA),
 CARD('気に入っていただけたら、', 'チャンネル登録をお願いします。', bg=BG_CASTLE),
 # 01 1万ぶんの1ミリ (23-51)
 CH('01', '1万ぶんの1ミリ', '金箔とは何か', BG_BAMBOO),
 stack(hammer=1, strikes=1, labels=[LB('金箔とは', 1240, 380, '金を叩いて薄く延ばしたもの')]),
 KP('area', '金はよく延び広がる（模式図）', n=30, labels=[LB('金属の中でも', 200, 330, '特によく延び広がる')]),
 KP('area', '1グラムの金（模式図）', n=400, unit='面積', labels=[LB('1グラムの金が', 200, 330, '新聞紙を広げたほどに')]),
 stack(hammer=1, strikes=1, labels=[LB('叩いても', 1240, 380, '割れず、裂けずに広がる', hi=1)]),
 P('buddha', span=(1700, 1500), stamp='阿弥陀如来坐像（金の仕上げ）· 1250年ごろ', text=T('この性質があるからこそ', '昔から金を薄くして使ってきた')),
 leaf(float=1, labels=[LB('薄くなるほど', LX, 420, '扱いは難しくなる')]),
 leaf(float=1, labels=[LB('1万ぶんの1ミリ', LX, 420, '自分の形を保つことさえ危うい', hi=1)]),
 leaf(float=1, breath=1, labels=[LB('湿った指で', LX, 420, '貼りつく'), LB('乾いた風で', LX, 560, '飛んでいく')]),
 leaf(enzuke=1, labels=[LB('竹で作った箸で扱う', LX, 420, '静かに浅く呼吸しながら')]),
 CARD('素手で持ち上げられる', '物ではない。'),
 P('chuson_sutra', [1200, 531, 0], (2300, 1700), stamp=ST_SUTRA, text=T('しかも', '金は錆びない')),
 P('chuson_sutra', [1700, 531, 0], (1400, 1200), stamp=ST_SUTRA, text=T('何百年たっても', '色が変わらず、輝きが曇らない')),
 P('igarashi', span=(2200, 1700), stamp='蒔絵の硯箱（五十嵐不尽）· 17世紀後半〜18世紀初め', text=T('蒔絵', '漆の器に金の模様を描く')),
 leaf(labels=[LB('薄く延ばしても', LX, 420), LB('金は金のまま', LX, 520, hi=1)]),
 P('poppies', span=(1950, 1500), stamp=ST_POPPY, text=T('少ない量の金で', '広い面を長く輝かせる')),
 leaf('縁付金箔（模式図）', enzuke=2, labels=[LB('縁付金箔', LX, 420, '金沢の伝統の金箔', hi=1)]),
 leaf('縁付金箔（模式図）', enzuke=2, labels=[LB('和紙が', LX, 420, 'ひと回り外側を縁取る')]),
 leaf('縁付金箔（模式図）', enzuke=2, labels=[LB('その姿から', LX, 420), LB('縁付', LX, 520, hi=1, s=56)]),
 CARD('選定保存技術', kicker='文化庁が選んだ技 · 縁付金箔の製造', sub='文化財を守るために欠かせない技', fs=84, gold=1),
 P('dainichi', span=(1400, 1250), stamp='大日如来坐像 · 12世紀', text=T('極めて薄くしなやか', '文化財の修理に欠かせない')),
 hist([{'y': 2014, 'label': '選定保存技術に', 'sub': '2014年', 'side': 1, 'hi': True}]),
 ROWS('選定保存技術とは', [('対象', '文化財を守るのに欠かせない材料や道具を作る技'), ('そのうち', '守る手立てが要るもの'), ('選ぶのは', '国', 1)]),
 CARD('代わりのきかない、', '材料。'),
 CARD('ここで、', '1つの問いが浮かぶ。'),
 stack(hammer=1, strikes=1, labels=[LB('叩くだけで薄くなるなら', 1240, 380), LB('なぜ職人の技が要るのか', 1240, 470, hi=1)]),
 CARD('金を叩くこと自体は、', '世界の多くの土地で古くから。', fs=64),
 leaf(labels=[LB('1万ぶんの1ミリの箔を', LX, 420, '色つやを保ったまま揃えて作る'), LB('たやすくない', LX, 560, hi=1)]),
 stack(labels=[LB('鍵は', 1240, 380), LB('金を挟むものの側に', 1240, 470, hi=1)]),
 # 02 紙で打つ国 (52-80)
 CH('02', '紙で打つ国', '金を挟むもの', B('sumiyoshi', None, 2000, .3)),
 stack('むき出しの金を叩くと（模式図）', bare=1, layers=3, hammer=1, strikes=1, labels=[LB('金同士がくっついて破れる', 1240, 380), LB('槌の跡も残る', 1240, 470)]),
 stack(hammer=1, strikes=1, labels=[LB('1枚ずつ挟んで重ね', 1240, 380), LB('束ごと叩く', 1240, 470, hi=1)]),
 THEO('何に挟むか', [{'k': '動物の皮', 'name': 'ヨーロッパ'}, {'k': '紙', 'name': '日本'}]),
 THEO('何に挟むか', [{'k': '動物の皮', 'name': 'ヨーロッパ'}, {'k': '紙', 'name': '日本'}], hi=[0, 1]),
 stack('ヨーロッパの箔打ち（模式図）', sheet='skin', labels=[LB('牛の腸の膜', 1240, 380, '薄く加工して使う', hi=1)]),
 CARD('ゴールドビーターズスキン', kicker='英語では', sub='金を打つ人の皮', fs=72),
 stack('ヨーロッパの箔打ち（模式図）', sheet='skin', labels=[LB('透き通る', 1240, 380), LB('裂けにくい', 1240, 450), LB('厚みが揃う', 1240, 520)]),
 stack('日本の箔打ち（模式図）', labels=[LB('和紙', 1240, 380, '金を和紙に挟む', hi=1)]),
 stack('日本の箔打ち（模式図）', labels=[LB('質のよい和紙', 1240, 380, '箔打ちに回すことができた')]),
 CARD('優れた和紙が手に入ること', kicker='金沢美術工芸大学の研究者の論文', sub='それが日本の箔打ちを支えたと指摘', fs=60),
 THEO('何に挟むか', [{'k': '動物の皮', 'name': 'ヨーロッパ'}, {'k': '紙', 'name': '日本'}], hi=[1]),
 CARD('ここに、日本の金箔の', '出発点がある。'),
 hist(),
 P('kitora_z17', KITORA, (1500, 1250), rings=[{'at': KITORA, 'r': 50, 'label': 'キトラ古墳', 'side': 1, 'col': 'gold'}], text=T('奈良県明日香村', '天井に星空が描かれた古墳')),
 KP('stars', 'キトラ古墳の天井（模式図）', labels=[LB('星の1つ1つに', 1180, 420, '金箔', hi=1)]),
 hist([], hl=700),
 KP('stars', 'キトラ古墳の天井（模式図）', labels=[LB('1300年ほど前', 1180, 420, 'すでに金を薄く打って貼る技')]),
 hist([], hl=1124),
 P('chuson_z17', CHUSON, (1500, 1250), rings=[{'at': CHUSON, 'r': 50, 'label': '中尊寺金色堂', 'side': 1, 'col': 'gold', 'sub': '1124年に棟上げ'}], text=T('岩手県平泉', '中尊寺金色堂')),
 AZ('chain', '金色堂の仕上げ（模式図）', steps=[{'label': '木の堂', 'col': WOOD}, {'label': '黒漆を塗る', 'col': BLACK, 'sub': '縁側から軒先まで'}, {'label': '金箔を押す', 'col': GOLD}], hi=2),
 P('chuson_z17', CHUSON, (1000, 900), text=T('900年前', '建物1棟をまるごと金色に')),
 AZ('chain', '金色の堂や仏像を支えた仕事', steps=[{'label': '金を掘る', 'col': '#8A7A5A'}, {'label': '運ぶ', 'col': GREY}, {'label': '打つ', 'col': GOLD}, {'label': '貼る', 'col': '#F2D890'}]),
 CARD('どこで、誰が打っていたのか。', '記録はほとんど残っていない。', fs=60),
 P('dainichi', span=(1500, 1300), stamp='大日如来坐像 · 12世紀', text=T('箔は', '使われた場所で語られてきた')),
 MAP(JAPAN, places=[PL(NARA, 'キトラ古墳', -1, col='gold', sub='奈良'), PL(HIRAIZUMI, '中尊寺金色堂', 1, col='gold', sub='平泉')], note='小さな星から、堂そのものへ'),
 MAP(JAPAN, places=[PL(NARA, '奈良', -1, col='gold'), PL(HIRAIZUMI, '平泉', 1, col='gold')], note='ここまでの舞台は奈良と平泉'),
 MAP(JAPAN, places=[PL(NARA, '奈良', -1), PL(HIRAIZUMI, '平泉', 1), PL(KANAZAWA, '金沢 ？', -1, col='gold')], note='金沢の名は、まだどこにも出てこない'),
 CARD('金沢に技が根づいたのは、', 'いつで、何が可能にしたのか。', fs=60, bg=BG_CASTLE),
 # 03 金箔ができるまで (81-134)
 CH('03', '金箔ができるまで', '縁付金箔の工程', B('higashi_z16', HIGASHI, 1500)),
 proc3(),
 proc3(0),
 proc3(1),
 proc3(2),
 AZ('shades', '溶かし合わせる（色は目安）', items=[{'label': '純金', 'col': GOLD, 'hi': True}, {'label': '銀', 'col': '#C8C8C8', 'sub': 'ごくわずか'}, {'label': '銅', 'col': '#B87333', 'sub': 'ごくわずか'}]),
 AZ('shades', '混ぜる割合で色合いが変わる（色は目安）', items=[{'label': '青みがかる', 'col': '#D8C47A'}, {'label': '', 'col': GOLD}, {'label': '赤みがかる', 'col': '#D89A58'}]),
 ROWS('厚さの変化', [('合金を延ばした板', '帯のような薄い板')]),
 ROWS('厚さの変化', [('合金を延ばした板', 'およそ100ぶんの5ミリ（金沢の資料）', 1)]),
 proc3(0),
 ROWS('厚さの変化', [('合金を延ばした板', 'およそ100ぶんの5ミリ'), ('澄（ずみ）', 'およそ1000ぶんの1ミリ', 1)]),
 stack('澄打ち（模式図）', hammer=1, strikes=1, labels=[LB('打ちすぎれば', 1240, 380, '破れる'), LB('打ち足りなければ', 1240, 500, '厚みがむらに')]),
 proc3(1),
 stack('箔打ち（模式図）', gw=300, labels=[LB('澄を小さく切り分け', 1240, 380), LB('箔打紙に1枚ずつ挟む', 1240, 470, hi=1)]),
 stack('箔打ち（模式図）', gw=300, layers=13, labels=[LB('何百枚も重ねた束', 1240, 380)]),
 stack('箔打機（模式図）', gw=300, layers=13, hammer=1, strikes=1, rate=6, count='700回ほど', countSub='1分間に'),
 stack('箔打機（模式図）', gw=360, layers=13, hammer=1, strikes=1, rate=6, heat=1, labels=[LB('熱がこもる', 1240, 380, '打っては冷まし、また打つ')]),
 stack('箔打ち（模式図）', gw=600, labels=[LB('新しい紙に移し替え', 1240, 380, 'さらに打ち上げる')]),
 ROWS('厚さの変化', [('合金を延ばした板', 'およそ100ぶんの5ミリ'), ('澄（ずみ）', 'およそ1000ぶんの1ミリ'), ('金箔', 'およそ1万ぶんの1ミリ', 1)]),
 ROWS('厚さの変化', [('合金を延ばした板', 'およそ100ぶんの5ミリ'), ('澄（ずみ）', 'およそ1000ぶんの1ミリ'), ('金箔', 'およそ1万ぶんの1ミリ'), ('厚さは', 'およそ500ぶんの1に', 1)]),
 KP('area', '金の量は変わらない（模式図）', n=500, unit='面積', labels=[LB('面積は', 200, 330, 'およそ500倍に')]),
 leaf(light=1, labels=[LB('手のひらに載る金の板が', LX, 420), LB('光を通す膜に', LX, 520, hi=1)]),
 leaf(rough=1, frame=1, labels=[LB('竹の枠で', 1180, 420, '正方形に切り揃える')]),
 leaf(float=1, breath=1, labels=[LB('風が入れば舞い上がり', LX, 420), LB('指が触れれば貼りつく', LX, 520)]),
 P('st_shop', span=(2200, 1900), stamp=ST_ALBUM, text=T('戸を閉めた', '静かな部屋で')),
 CARD('本当に難しいのは、', '金を打つことではない。'),
 papers(),
 papers(0),
 AZ('shades', '紙を浸す液（色は目安）', items=LIQ),
 papers(note='これを何度も繰り返す'),
 CARD('仕上がるまでに', '3か月ほど。', gold=1),
 stack('仕込んだ紙（模式図）', gw=0, layers=6, labels=[LB('紙の表面に', 1240, 380, 'ごく薄い膜', hi=1)]),
 stack(hammer=1, strikes=1, labels=[LB('金は紙に貼りつかず', 1240, 380), LB('均一に広がる', 1240, 470, hi=1)]),
 CARD('紙の出来が悪ければ、', 'どんな腕でも箔はむらに。', fs=64),
 CARD('箔づくりは、', '紙づくり。', kicker='金沢の職人の間で', gold=1),
 five(0),
 five(1),
 five(2),
 five(3),
 five(4),
 five(note='1つでも欠ければ、1万ぶんの1ミリの箔は生まれない'),
 AZ('shades', '紙の仕込み（色は目安）', items=LIQ, note='加減を誤れば台なし'),
 CARD('このような手順を、', '1人が一代で思いつけるだろうか。', fs=60),
 leaf(light=1, labels=[LB('現代の目で見ると', LX, 420)]),
 leaf(light=1, labels=[LB('ごく薄い金は', LX, 420, '緑がかった光だけを通す')]),
 leaf(light=1, labels=[LB('透けて見えることが', LX, 420), LB('薄さの証', LX, 520, hi=1)]),
 stack(labels=[LB('紙の表面の膜が', 1240, 380, '金の滑りと艶を左右する')]),
 leaf(float=1, labels=[LB('湿り気のある空気', LX, 420, '静電気が起きにくい'), LB('箔が乱れにくい', LX, 560)]),
 P('castle_z17', CASTLE, (1700, 1400), text=T('古い記録の', '読み直し')),
 P('castle_z17', CASTLE, (1200, 1000), rings=[{'at': CASTLE, 'r': 90, 'label': '金沢城', 'side': 1, 'col': 'gold', 'sub': '御殿の再建の記録'}], text=T('当時の金箔は', 'どこから来たのか')),
 CARD('これらは、技の一部を', '説明しているにすぎない。', fs=64),
 MAP(JAPAN, places=[PL(KANAZAWA, '金沢 ？', -1, col='gold')], note='なぜ、ほかでもない金沢に'),
 CARD('その問いには、', 'まだはっきりした答えがない。'),
 th4(),
 # 04 紙が要という説 (135-160)
 CH('04', '紙が要という説', '説 1', B('futamata_z15', FCAM, 3500)),
 CARD('金は、', '買ってくることができる。'),
 papers(note='金を挟む紙は、何か月もかけて仕込まなければ手に入らない'),
 th4('説 1', hi=[0]),
 CARD('根拠は、', 'いくつかある。'),
 MAP(HOKURIKU, places=[PL(KANAZAWA, '金沢', -1), PL(FUTA, '二俣', 1, col='gold', sub='紙の里')], note='加賀藩の保護を受けて上質な紙を漉いてきた'),
 P('futamata_z15', FCAM, (4200, 3500), rings=[{'at': FUTA, 'r': 60, 'label': '金沢市二俣町', 'side': -1, 'col': 'gold', 'sub': '箔打紙にも使われた和紙'}]),
 AZ('chain', '近くにそろっていた人々', steps=[{'label': '紙を漉く', 'col': PAPER}, {'label': '紙を仕込む', 'col': LYE}, {'label': '金を打つ', 'col': GOLD}]),
 P('futamata_z15', FCAM, (3500, 3000), text=T('安土桃山時代の終わりごろ', '献上の紙を漉く場として')),
 CARD('加賀奉書', kicker='二俣で漉かれてきた上質な紙', fs=96),
 MAP(HOKURIKU, places=[PL(KANAZAWA, '箔の町 · 金沢', -1, col='gold'), PL(FUTA, '紙の里 · 二俣', 1, col='gold')], note='同じ藩の中に'),
 stack(hammer=1, strikes=1, labels=[LB('打つたびに', 1240, 380, '紙は少しずつ表情を変える')]),
 stack(labels=[LB('どの紙を', 1240, 380), LB('どの工程に回すか', 1240, 470)]),
 stack(labels=[LB('何回打ったら', 1240, 380), LB('新しい紙に替えるか', 1240, 470)]),
 CARD('紙と長く付き合う中でしか、', '身につかない判断。', fs=64),
 CARD('紙の知恵が、', '箔の質を決める。', gold=1),
 P('st_village', span=(2200, 1900), stamp=ST_ALBUM, text=T('こんな光景を', '思い浮かべてみたい')),
 P('kanbara', span=(2000, 1700), stamp=ST_KANBARA, text=T('冬の朝', '縁側に灰汁を張った桶')),
 P('st_street1', span=(2200, 1900), stamp=ST_ALBUM, text=T('母親が紙を1枚ずつ', '浸しては引き上げ、干していく')),
 P('st_street1', span=(1800, 1600), stamp=ST_ALBUM, text=T('そばで子どもが', '乾いた紙を指でそっとなでる')),
 CARD('表面がつるりとしてきたら、', '仕込みが進んだしるし。', fs=60),
 P('st_village', span=(1900, 1700), stamp=ST_ALBUM, text=T('書き残せない手触りが', '家の中で受け継がれた？')),
 WEAK(1, '紙が要'),
 MAP(JAPAN, places=J_KEY, note='紙が要であることは、江戸や京都の箔屋も知っていたはず'),
 AZ('shades', '灰汁や柿渋を使う知恵（色は目安）', items=LIQ[:2], note='金沢だけのものだったとは言い切れない'),
 CARD('なぜ金沢に集まったのかまでは、', '説明しきれない。', fs=60),
 # 05 雪と湿気の町 (161-182)
 CH('05', '雪と湿気の町', '説 2', B('kanbara', None, 2000, .3)),
 P('kanbara', span=(2300, 1900), stamp=ST_KANBARA, text=T('金沢は', '雨と雪の多い土地')),
 P('kanbara', span=(1800, 1600), stamp=ST_KANBARA, text=T('冬には重い雲', '空気はしっとりと湿る')),
 CARD('職人の腕に加えて、', '雨や雪の多い気候。', kicker='金沢の伝統工芸を紹介する資料', fs=64),
 leaf(float=1, labels=[LB('乾いた空気', LX, 420, '静電気が起きやすい'), LB('箔が吸い寄せられて乱れる', LX, 560)]),
 leaf(labels=[LB('湿り気のある空気', LX, 420, 'それが起きにくい', hi=1)]),
 P('futamata_z15', FCAM, (4000, 3300), text=T('紙を漉くにも、仕込むにも', 'よい水が要る')),
 P('futamata_z15', FCAM, (3300, 2800), text=T('金沢には', '紙づくりに向いた水があった？')),
 P('kanazawa_z14', KCITY, (13000, 11000), text=T('冬の金沢', '晴れの日が少ない')),
 stack('仕込んだ紙（模式図）', gw=0, layers=6, labels=[LB('湿り気の多い空気は', 1240, 380, '乾燥に弱い紙にもありがたい')]),
 stack('仕込んだ紙（模式図）', gw=0, layers=6, labels=[LB('乾きすぎて', 1240, 380, '割れるのを防ぐ？')]),
 P('snowwoman', [899, 1300, 0], (1700, 1500), to=[899, 1000, 0], stamp=ST_SNOW, text=T('冬の工房を', '思い浮かべてみたい')),
 P('kanbara', [1500, 700, 0], (1300, 1100), stamp=ST_KANBARA, text=T('外では', '雪が音もなく積もる')),
 leaf(enzuke=1, labels=[LB('閉めきった部屋', LX, 420, '小さな火鉢のそば'), LB('竹の箸で1枚ずつ', LX, 560)]),
 leaf(enzuke=1, labels=[LB('湿った空気が', LX, 420, 'かすかに部屋の中まで')]),
 leaf(enzuke=1, labels=[LB('箔をおとなしく', LX, 420, '紙の上にとどめておく', hi=1)]),
 CARD('気候そのものが、', '目に見えない道具の1つに。'),
 WEAK(2, '雪と湿気'),
 MAP(SEA, places=[PL(KANAZAWA, '金沢', -1, col='gold'), PL(NIIGATA, '新潟', 1), PL(TOYAMA, '富山', 1), PL(FUKUI, '福井', -1)], note='雨と雪が多いのは金沢だけではない'),
 MAP(SEA, places=[PL(KANAZAWA, '金沢', -1, col='gold'), PL(NIIGATA, '新潟', 1), PL(TOYAMA, '富山', 1), PL(FUKUI, '福井', -1)], note='日本海側には似た気候の町がいくつも'),
 CARD('都合のよい条件の1つではあっても、', 'それだけで産地は生まれない。', fs=56),
 CARD('技を持ちこみ、守る人がいなければ、', '箔は生まれない。', fs=56),
 # 06 加賀藩という土台 (183-206)
 CH('06', '加賀藩という土台', '説 3', BG_CASTLE),
 P('maeda_armor', [900, 1000, 0], (1500, 1300), to=[900, 1300, 0], stamp='前田家の甲冑 · 18世紀', text=T('加賀藩を治めた前田家', '京都や江戸から名工を招いた')),
 CARD('百万石', kicker='加賀藩', sub='と呼ばれた大きな藩', fs=110, gold=1),
 P('doho', span=(2200, 1800), stamp='蒔絵の硯箱（五十嵐道甫）· 17世紀後半', text=T('その財力が', '金をふんだんに使う工芸を支えた')),
 P('igarashi', span=(1900, 1600), stamp='蒔絵の硯箱（五十嵐不尽）· 17世紀後半〜18世紀初め', text=T('御細工所', '漆や金工の技が磨かれた')),
 kaga(),
 kaga(hi=(1593,)),
 MAP(HOKURIKU, places=[PL(KANAZAWA, '金沢', -1)], regions=[{'at': NOTO, 'rx': .5, 'ry': .45, 'label': '能登', 'col': 'gold'}], note='この頃の能登に箔を打つ職人がいた'),
 kaga(hi=(1593,), note='金沢の箔の歴史は安土桃山時代に遡る'),
 P('sakura', span=(2300, 1900), stamp=ST_SAKURA, text=T('金箔は', '藩の暮らしの中で大量に')),
 P('plum', span=(2300, 1800), stamp=ST_PLUM, text=T('襖 · 天井 · 屏風', '漆器の蒔絵')),
 P('plum', span=(1700, 1400), stamp=ST_PLUM, text=T('どれも', '金の輝きを欠かせない')),
 AZ('chain', '使う側と作る側', steps=[{'label': '箔を使う\n工芸', 'col': '#B08A4A'}, {'label': '箔を作る\n技', 'col': GOLD}], arrows=['求める'], hi=1),
 CARD('需要が、町の中に', '箔の職人を引き寄せた。'),
 P('bamboo', span=(2300, 1900), stamp=ST_BAMBOO, text=T('御殿の大広間を', '思い浮かべてみたい')),
 leaf('箔を置く（模式図）', labels=[LB('漆を塗った下地に', LX, 420), LB('1枚ずつ置いていく', LX, 520)]),
 leaf('箔を置く（模式図）', float=1, breath=1, labels=[LB('わずかな息で揺れる', LX, 420, '口を結んだまま手を運ぶ')]),
 P('sumiyoshi', span=(2300, 1900), stamp='金地の屏風「住吉大社図」· 17世紀初め', text=T('若い弟子は', '師匠の手の角度を目に焼きつける')),
 CARD('藩の大きな仕事は、', '職人を鍛える場でもあった。'),
 WEAK(3, '加賀藩の保護', big=True),
 kaga([E1696, E1864], spans=[BAN]),
 kaga([hi_(E1808)], note='2年ほどで御殿を建て直した'),
 CARD('使われた金箔の大部分は、', '買い入れたものだった。', kicker='再建の記録を調べた研究', fs=64),
 CARD('藩の保護だけで、', '産地になったとは言えない。'),
 # 07 禁じられた箔打ち (207-233)
 CH('07', '禁じられた箔打ち', '説 4', B('st_shop', None, 2200, .3)),
 CARD('厳しい制限の下でこそ、', '技は絶えずにつながれた。'),
 MAP(JAPAN, places=[PL(EDO, '江戸幕府', 1, col='gold')], note='金や銀の流れを厳しく見張っていた'),
 MAP(JAPAN, places=[PL(EDO, '江戸', 1, col='gold'), PL(KYOTO, '京都', 1, col='gold'), PL(KANAZAWA, '金沢 ×', -1, col='red')], note='1696年 · 江戸と京都以外で金箔を作ることを禁止'),
 kaga([hi_(E1696)]),
 kaga([E1696, E1864], spans=[BAN]),
 CARD('だが、技は', '消えなかったと伝えられる。'),
 P('st_shop', span=(2200, 1900), stamp=ST_ALBUM, text=T('加賀藩では', '密かに製造を続けていた？')),
 THEO('腕を鈍らせない工夫', [{'k': '真鍮', 'name': '金を使わない\n箔を打つ'}, {'k': '打ち直し', 'name': '仕入れた箔を\n打ち直す'}]),
 CARD('金箔を打つことを、', '公に認めてほしい。', kicker='粘り強く願い出続けた'),
 kaga([E1696, hi_(E1864)], spans=[BAN]),
 kaga([E1696, hi_(E1864), hi_(E1868)], spans=[BAN]),
 kaga([E1696, hi_(E1864), E1868], spans=[BAN], note='公に認められたのは最後の最後'),
 CARD('その数年の差が、', '後の明暗を分けた？'),
 P('st_street1', span=(2200, 1900), stamp=ST_ALBUM, text=T('夜の町家を', '思い浮かべてみたい')),
 P('st_shop', span=(1800, 1600), stamp=ST_ALBUM, text=T('表の戸は閉ざされ', '明かりは小さく絞られる')),
 stack('真鍮の板を打つ（模式図）', hammer=1, strikes=1, labels=[LB('奥の部屋で', 1240, 380, '真鍮の板を紙に挟んで黙々と')]),
 stack('真鍮の板を打つ（模式図）', labels=[LB('いつか金を打てる日', 1240, 380, '手が覚えていなければ意味がない')]),
 CARD('腕を鈍らせないように、', '打ち続けた人々がいた？'),
 kaga([E1696, E1864, hi_(E1868)], spans=[BAN]),
 MAP(JAPAN, places=[PL(KANAZAWA, '金沢', -1, col='gold'), PL(EDO, '江戸', 1)], routes=[RT(KANAZAWA, p, None, col='gold', dashed=1, t=.2 + i * .15, wd=3) for i, p in enumerate([EDO, KYOTO, [34.69, 135.50], [35.18, 136.90], [38.27, 140.87]])], note='金沢の箔が広く出回るように'),
 CARD('厳しい時代を耐えた技が、', '時代の変わり目に表へ。'),
 WEAK(4, '禁じられた箔打ち'),
 CARD('隠れて続けた仕事は、', '記録に残りにくい。'),
 MAP(HOKURIKU, places=[PL(KANAZAWA, '金沢', -1)], regions=[{'at': NOTO, 'rx': .5, 'ry': .45, 'label': '能登', 'col': 'gold'}], note='元禄以降、能登の箔打ちの流れはどこまで保たれたのか'),
 kaga([hi_(E1808)], note='1808年より前の金沢 · 箔屋はあっても箔打ちはなかった？'),
 CARD('確かめる手がかりは、', '乏しい。'),
 # 08 決着はついていない (234-251)
 CH('08', '決着はついていない', '4つの見方を並べて', BG_SAKURA),
 th4('4つの見方', hi=[0]),
 th4('4つの見方', hi=[1]),
 th4('4つの見方', hi=[2]),
 th4('4つの見方', hi=[3]),
 CARD('4つの説は、', '互いを打ち消し合わない。'),
 flow([0]),
 flow([1, 2]),
 flow([3]),
 flow(note='4つの説は、1本の流れの中で重なり合う'),
 CARD('だが、それを裏づける記録は', 'まだ足りない。', fs=64),
 CARD('いつ、誰が、どこで', '技を絶やさずにいたのか。'),
 CARD('その答えは、', '古文書の中に眠ったまま。', bg=B('chuson_sutra', None, 2000, .25)),
 CARD('記録が少ないのには、', '理由もある。'),
 leaf(float=1, labels=[LB('小さく軽い箔', LX, 420, '作った人の名は残らない')]),
 kaga([E1696, E1864], spans=[BAN], note='禁じられていた時代の仕事なら、なおさら'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 09 今も金沢で (252-297)
 CH('09', '今も金沢で', '金沢の箔のいま', B('higashi_z16', HIGASHI, 1500)),
 stack('箔打機（模式図）', gw=360, layers=13, hammer=1, strikes=1, rate=6, labels=[LB('明治以降', 1240, 380, '機械で打つ工夫も')]),
 BAR99,
 THEO('今の金箔の作り方', [{'k': '縁付', 'name': '仕込んだ和紙で\n打つ'}, {'k': '断切', 'name': '工業製の紙で\n打つ'}]),
 THEO('今の金箔の作り方', [{'k': '縁付', 'name': '仕込んだ和紙で\n打つ'}, {'k': '断切', 'name': '工業製の紙で\n打つ'}], hi=[1]),
 THEO('今の金箔の作り方', [{'k': '縁付', 'name': '仕込んだ和紙で\n打つ'}, {'k': '断切', 'name': '工業製の紙で\n打つ'}], hi=[0]),
 CARD('20人ほど', kicker='縁付金箔の職人', sub='と伝える記事もある', fs=110, gold=1),
 leaf('縁付金箔（模式図）', enzuke=2, labels=[LB('それでも', LX, 420, '縁付の技は守られてきた', hi=1)]),
 hist([{'y': 2014, 'label': '選定保存技術に', 'sub': '2014年', 'side': 1, 'hi': True}]),
 hist([{'y': 2014, 'label': '選定保存技術に', 'sub': '2014年', 'side': 1}, {'y': 2020, 'label': 'ユネスコ無形文化遺産に', 'sub': '2020年', 'side': -1, 'hi': True}]),
 ROWS('ユネスコ無形文化遺産（2020年）· 17の技をひとまとめに', UNESCO + [('…', '')]),
 ROWS('ユネスコ無形文化遺産（2020年）· 17の技をひとまとめに', UNESCO + [('金箔', '建物を彩り守る材料', 1)]),
 P('castle_z17', CASTLE, (1600, 1300), text=T('寺社や城の修理で', '古い金色をよみがえらせる')),
 papers(note='金沢の工房では今も'),
 proc3([0, 1, 2]),
 five([2, 4], note='機械が打つようになった今も、手の仕事は変わらない'),
 CARD('その骨格は、何百年も前と', 'ほとんど同じ。', fs=64),
 stack('役目を終えた箔打紙（模式図）', gw=0, layers=6, labels=[LB('役目を終えた紙にも', 1240, 380, 'もう1つの暮らし')]),
 stack('役目を終えた箔打紙（模式図）', gw=0, layers=6, labels=[LB('表面がなめらか', 1240, 380, '肌の脂をよく吸う', hi=1)]),
 CARD('あぶらとり紙', kicker='金沢では', fs=110),
 AZ('chain', '金を打つための紙が', steps=[{'label': '箔打紙', 'col': PAPER}, {'label': 'あぶらとり紙', 'col': '#F0E8D6'}], hi=1),
 CARD('無駄を出さずに、', '物を使い切る知恵。'),
 P('jubako', span=(2200, 1800), stamp='蒔絵の重箱（柴田是真）· 19世紀半ば', text=T('私たちの暮らしのそばに', '思いのほか金箔がある')),
 P('tebako', span=(2100, 1700), stamp='蒔絵の手箱 · 15世紀前半', text=T('漆の器に光る', '蒔絵の線')),
 P('zeshin_cups', span=(2100, 1700), stamp='漆の盃（柴田是真）· 1878年ごろ', text=T('正月の祝いの酒に', '浮かぶ金色のかけら')),
 P('boats', span=(1900, 1500), stamp='俵屋宗達「舟図屏風」· 17世紀', text=T('寺の柱や屏風の上で', '何百年たっても曇らない輝き')),
 leaf(light=1, labels=[LB('誰かの手で', LX, 420), LB('1万ぶんの1ミリまで', LX, 520, hi=1)]),
 P('higashi_z16', HIGASHI, (1600, 1300), rings=[{'at': HIGASHI, 'r': 70, 'label': 'ひがし茶屋街', 'side': 1, 'col': 'gold'}], text=T('金沢の町を歩けば', '金箔の小物や菓子の店')),
 leaf(enzuke=1, labels=[LB('旅先で', LX, 420, '金箔を貼る体験')]),
 CARD('すごいと声高に言う必要は、', 'ないのかもしれない。', fs=64),
 AZ('chain', '受け継がれてきたもの', steps=[{'label': '紙を仕込む\n根気', 'col': PAPER}, {'label': '金を透けるほど\n薄く打つ技', 'col': GOLD}], hi=[0, 1]),
 CARD('その事実だけで、', '十分なのだと思う。'),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0]),
 th4('あなたはどの説？', hi=[1]),
 th4('あなたはどの説？', hi=[2]),
 th4('あなたはどの説？', hi=[3]),
 COMMENT('あなたのお考えを', 'コメント欄でお聞かせください'),
 COMMENT('金沢を訪ねた思い出や', '金箔の思い出もぜひ'),
 P('sakura', span=(2300, 1900), stamp=ST_SAKURA, text=T('次に金色の器や屏風を', '目にしたら')),
 five(note='その輝きの奥には、紙を仕込み、金を打ち続けた長い時間'),
 P('incense', span=(2100, 1700), stamp='蒔絵の香合 · 18世紀', text=T('博物館のガラスの向こうだけに', 'ある話ではない')),
 P('kanazawa_z14', KCITY, (14000, 12000), text=T('あなたの暮らしのすぐそばに', '今も息づく歴史')),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 P('castle_z17', CASTLE, (2000, 1700), text=T('これからも', 'この国の奥深い謎を1つずつ')),
 CARD('それではまた、', '次の謎で。', bg=BG_CASTLE),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {23: '01', 52: '02', 81: '03', 135: '04', 161: '05', 183: '06', 207: '07', 234: '08', 252: '09'}
for n, num in CHK.items(): assert S[n - 1].get('num') == num, (n, num, S[n - 1])
# a timeline with `hl` highlights the event in that year
for s in S:
    if s.get('layout') == 'timeline' and 'hl' in s:
        y = s.pop('hl'); s['events'] = [dict(e, hi=e['y'] == y) for e in s['events']]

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
    s.pop('fb', None)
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
ALWAYS = {'timeline', 'bars', 'aizome', 'kinpaku'}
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
       'title': '金沢と金箔 1万ぶんの1ミリの謎', 'title_en': 'Kanazawa Gold Leaf: One Ten-Thousandth of a Millimetre', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '屏風・蒔絵・仏像・浮世絵・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。屏風・蒔絵・浮世絵は金箔や金沢そのものではなく参考の資料です',
                   '音声　VOICEVOX:青山龍星',
                   '金箔・箔打ち・キトラ古墳の天井・工程の図は、台本をもとにした模式図です。色は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
