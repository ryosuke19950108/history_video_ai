#!/usr/bin/env python3
"""Scene assignment for 鰹節はなぜ硬いのか (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; no joins), in order → scenes.json.
Layouts: index.html `L.*` (katsuo is this film's addition: the skipjack, katsuobushi blocks by stage, the box plane, the boiling vat, the bone tub,
the smoking room, the block in cross-section (water, crust, mold, fat), the mold room ⇄ sun cycle, sun drying, a shrine roof with katsuogi,
a ranking sheet and a bowl — all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only and GSI aerials; photos are chosen by role (roles.py). The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('yamagawa', 'makurazaki', 'yaizu', 'usa', 'inami')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Utagawa Hiroshige': '歌川広重', 'Kitagawa Utamaro': '喜多川歌麿', 'Suzuki Harunobu': '鈴木春信', 'Utagawa Kuniyoshi': '歌川国芳',
      'Utagawa Kunisada': '歌川国貞', 'Utagawa Toyokuni': '歌川豊国', 'Kawase Hasui': '川瀬巴水', 'Utagawa Hiroshige II (Shigenobu)': '二代歌川広重', 'Raimund von Stillfried': 'シュティルフリート',
      'Felice Beato': 'ベアト', 'Kusakabe Kimbei': '日下部金兵衛', 'Ogawa Kazumasa': '小川一真', 'Tamamura Kozaburo': '玉村康三郎', 'Totoya Hokkei': '魚屋北渓', 'Keisai Eisen': '渓斎英泉'}
PHOTO = {}
for f in ('SOURCES.jsonl', 'SOURCES_clips.jsonl'):
    if not os.path.exists(f): continue
    for l in open(f, encoding='utf-8'):
        if not l.strip(): continue
        r = json.loads(l)
        if not r['source'].startswith('GSI'):
            c = r['credit']
            for en, ja in JA.items(): c = c.replace(en, ja)
            c = re.sub(r'(Unknown|Unidentified)[^・]*・', '', c.replace('／', '・').replace('作者不詳・', ''))
            PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c.replace('Public domain', 'パブリックドメイン')

A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), **kw}
def FULL(k): return min(A[k]['w'] * .98, A[k]['h'] * 16 / 9 * .98) if k in A and A[k]['z'] is None else 1500
def CLIP(key, start=0, **kw): return {'layout': 'clip', 'clip': key, 'start': start, **kw}
def PF(img, z0=1.0, z1=.86, **kw):
    f = FULL(img)
    return P(img, None, (int(f * z0), int(f * z1)), **kw)
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg=None): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg, '_chbg': True}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'year', 'bg': kw.pop('bg', None), **kw}
def B(img, at=None, span=1500, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def AZ(mode, kicker=None, **kw): return {'layout': 'aizome', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(pts, label=None, **kw): return {'pts': pts, 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def BARS(kicker, items, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': [{'label': a, 'value': b, 'text': c, 'hi': h} for a, b, c, h in items], 'bg': kw.pop('bg', None), **kw}
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)

def KT(mode, kicker=None, **kw): return {'layout': 'katsuo', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def fish(*l, k='カツオ（模式図）', **kw): return KT('fish', k, labels=one(l, 250), **kw)
def bushi(st, *l, k='鰹節（模式図）', **kw): return KT('bushi', k, st=st, labels=one(l, 290), **kw)
def items(its, *l, k='鰹節（模式図）', **kw): return KT('bushi', k, items=its, labels=one(l, 300), **kw)
def shave(*l, k='削り器（模式図）', **kw): return KT('shave', k, labels=one(l, 300), **kw)
def pot(*l, k='煮る（模式図）', **kw): return KT('pot', k, labels=one(l, 300), **kw)
def tub(*l, k='骨を抜く（模式図）', **kw): return KT('tub', k, labels=one(l, 300), **kw)
def smoke(n, *l, k='いぶす（模式図）', max=10, **kw): return KT('smoke', k, n=n, max=max, labels=one(l, 150, 36), **kw)
def sect(*l, k='節の断面（模式図）', **kw): return KT('section', k, labels=one(l, 272, 38), **kw)
NAMES = ['一番カビ', '二番カビ', '三番カビ', '四番カビ']
def cyc(n, *l, k='カビ付けと日干し（模式図）', **kw): return KT('cycle', k, n=n, max=4, names=NAMES, labels=one(l, 150, 36), **kw)
def sun(*l, k='日に干す（模式図）', **kw): return KT('sun', k, labels=one(l, 160, 38), **kw)
def roof(*l, k='神社の屋根（模式図）', **kw): return KT('roof', k, labels=one(l, 200, 38), **kw)
def banz(*l, k='鰹節の番付（模式図）', **kw): return KT('banzuke', k, labels=[LB(v, 160, 380 + i * 64, s=38, al='left') for i, v in enumerate(l)], **kw)
def bowl(*l, k='だし（模式図）', **kw): return KT('bowl', k, labels=one(l, 260, 40), **kw)

TH4 = [{'k': '説 1', 'name': '紀州の\n漁師'}, {'k': '説 2', 'name': '南の海から\n来た煙'}, {'k': '説 3', 'name': '船の中の\n偶然'}, {'k': '説 4', 'name': '江戸の舌が\n育てた'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def WK(n, name, txt, lead='だが、'): return CARD(*([lead] if lead else []), txt, kicker=f'説 {n} · {name}')
PROC1 = [{'label': '煮る', 'sub': '90分ほど', 'col': '#C49A7E'}, {'label': '骨を\n抜く', 'sub': '水の中で', 'col': '#7FA8C9'}, {'label': 'いぶす', 'sub': '10回以上', 'col': '#E07A3A'}, {'label': '荒節', 'sub': '', 'col': '#2E211A'}]
PROC2 = [{'label': '削る', 'sub': '表面を', 'col': '#A36A3C'}, {'label': 'カビ\n付け', 'sub': '湿った部屋', 'col': '#B9BC9E'}, {'label': '日に\n干す', 'sub': 'くり返す', 'col': '#F2C14E'}, {'label': '本枯節', 'sub': 'およそ半年', 'col': '#8C6845'}]
def proc1(hi=None, **kw): return AZ('chain', '本枯節ができるまで（1）', steps=PROC1, hi=hi, dt=.3, **kw)
def proc2(hi=None, **kw): return AZ('chain', '本枯節ができるまで（2）', steps=PROC2, hi=hi, dt=.3, **kw)
DRY = [{'label': '火', 'sub': '煙でいぶす', 'col': '#E07A3A'}, {'label': '日', 'sub': '日に干す', 'col': '#F2C14E'}, {'label': 'カビ', 'sub': '小さな生き物', 'col': '#B9BC9E'}]
STAGES = [{'st': 'ara', 'label': '荒節'}, {'st': 'kare', 'mold': .45, 'label': '枯節'}, {'st': 'kare', 'mold': .9, 'label': '本枯節'}]
WEIGHT = [{'st': 'fish', 'sz': 1, 'label': '生のカツオ', 'sub': '6キロ'}, {'st': 'ara', 'sz': .6, 'label': '荒節', 'sub': '1.3キロ'}, {'st': 'kare', 'mold': .8, 'sz': .53, 'label': '本枯節', 'sub': '900グラム'}]

def year(y, label, sub, side, hi=False): return ev(y, label, sub, side, hi)
E712 = ev(712, '古事記', '「堅魚」の言葉', 1); E720 = ev(740, '奈良時代の法律', '都へ納める品にカツオ', -1); E1343 = ev(1343, 'イブン・バットゥータ', 'モルディブを訪れる', 1)
E1513 = ev(1513, '「かつおぶし」の名', '種子島の家の記録', -1); E1674 = ev(1674, '紀州の漁師', '土佐の宇佐へ（伝承）', 1); E1822 = ev(1822, '鰹節の番付', '上位に土佐', -1)
def atl(evs, **kw): return TL('鰹節の歩み', [650, 1900], 100, list(evs), **kw)

JP = {'c': [35.0, 136.0], 'w': 17}
KYUSHU_S = {'c': [30.6, 130.4], 'w': 5.5}
SW = {'c': [33.4, 134.6], 'w': 9}
IND = {'c': [15.0, 103.0], 'w': 72}
WORLD = {'c': [42.0, 68.0], 'w': 170}
HACHINOHE = [40.51, 141.49]; NARA = [34.69, 135.80]; IZU = [34.75, 138.95]; SURUGA = [35.0, 138.38]; TANE = [30.6, 131.0]; GAJA = [29.9, 129.54]
INAMI = [33.81, 135.22]; USA = [33.43, 133.45]; TOSA_OFF = [32.6, 133.4]; OSAKA = [34.68, 135.47]; EDO = [35.68, 139.77]; BOSO = [35.1, 140.0]
MAKURA = [31.27, 130.3]; YAMAGAWA = [31.2, 130.63]; YAIZU = [34.87, 138.32]; KOCHI = [33.56, 133.53]; EHIME = [33.84, 132.77]
MALDIVES = [4.17, 73.5]; CALICUT = [11.25, 75.78]; GALLE = [6.03, 80.22]; MALACCA = [2.19, 102.25]; NAHA = [26.21, 127.68]; KYUSHU = [31.6, 130.5]; BRETAGNE = [47.87, -3.92]; JAPAN = [35.4, 138.7]
KURO = RT([[24.5, 123.5], [27.5, 127.8], [30.2, 131.0], [32.6, 134.0], [33.7, 137.0], [34.9, 140.4], [36.3, 142.2]], '黒潮', col='teal', noarrow=1, wd=6, lat=[31.2, 134.2], ls=30)
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}
S = [
 # はじめに (1-20)
 PH('fish_print', text=T('指で押せばへこむ魚が', 'なぜ木のように硬い')),
 fish(('揚がったばかりのカツオ　身の7割が水', 1), water=1),
 CARD('放っておけば、', 'その日のうちに傷み始める。'),
 PH('fish_market', text=T('昔から', '足の早い魚')),
 bushi('kare', ('鰹節は、何か月も腐らない', 1), mold=.6),
 bushi('kare', '叩き合わせれば、拍子木のような澄んだ音', mold=.6, tap=1, k='音を聞く（模式図）'),
 CARD('鰹節は、世界一硬い食品と', '称されるもの', kicker='農林水産省の資料', gold=1),
 CARD('硬さを並べて測った記録が', 'あるわけではない。'),
 shave(('かんなで削って食べるもの', 1)),
 CARD('もっと不思議な', 'ことがある。'),
 bushi('kare', 'この硬さを仕上げるのは、', ('カビ', 1), mold=1, moldanim=1, k='カビを付ける（模式図）'),
 PH('mold_micro', text=T('食べ物を腐らせる厄介者', 'わざわざ魚に生やした')),
 cyc(1, 'しかも1度ではない'),
 cyc(2, '生やしては日に干し、また生やす'),
 cyc(4, 'くり返して、あの硬さに'),
 CARD('誰が、なぜ、', 'そんなことを思いついたのか。', gold=1),
 PH('kitchen', text=T('今回は', '台所のいちばん身近な謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 削って食べる魚 (21-52)
 CH('01', '削って食べる魚', '鰹節とは'),
 shave(('しゅっしゅっという音', 1)),
 PH('kitchen2', text=T(None, '朝の台所の記憶')),
 shave('木の箱にかんなの刃を仕込んだ', ('削り器', 1)),
 shave('向こうが透けるほどの', ('花びら', 1), petal=1),
 bowl('湯に落とせば、たちまちよい香り', flakes=1),
 items(STAGES, '鰹節にはいくつかの段階がある', k='鰹節の段階（模式図）', arrows=False),
 items(STAGES, '煮て、煙でいぶして乾かした', ('荒節', 1), k='鰹節の段階（模式図）', arrows=False, hi=0),
 items(STAGES, '今の削り節の多くは', ('荒節から', 1), k='鰹節の段階（模式図）', arrows=False, hi=0),
 items(STAGES, 'カビを付けて干す作業を重ねた', ('枯節', 1), k='鰹節の段階（模式図）', arrows=False, hi=1),
 items(STAGES, '中でも手間をかけた', ('本枯節', 1), k='鰹節の段階（模式図）', arrows=False, hi=2),
 CARD('「枯れる」は、', '衰えるという意味だけではない。'),
 PH('noh', text=T('芸の世界では', '深みが出ることを「枯れる」')),
 bushi('kare', '水も脂も抜けきった節', mold=.9, k='本枯節（模式図）'),
 CARD('削り方ひとつで、', '味わいまで変わる。'),
 shave('薄く削れば、すぐに香りが立つ', petal=1, k='薄削り（模式図）'),
 shave('厚く削れば、じっくり煮出して濃いだし', thick=1, k='厚削り（模式図）'),
 PH('soba', text=T('そば屋の汁の力強さ', '厚削りを長く煮て')),
 CARD('同じ1本の節が、', '刃の当て方で別の顔を見せる。'),
 CARD('数字で見ると、', 'その変わりようがよくわかる。'),
 items(WEIGHT, '6キロのカツオが、荒節で1.3キロほど', k='重さの変化（台本の数字）', hi=1, y=600, gap=560),
 items(WEIGHT, '本枯節まで仕上げると、わずか900グラム', k='重さの変化（台本の数字）', hi=2, y=600, gap=560),
 items(WEIGHT, ('元の重さの6ぶんの1ほど', 1), k='重さの変化（台本の数字）', hi=2, y=600, gap=560),
 BARS('身の中の水（台本の数字）', [('生のカツオ', 70, '約7割', False), ('本枯節', 15, '15パーセント前後', True)], max=100),
 CARD('6匹ぶんの魚が、', '1匹ほどの重さになる計算。'),
 CARD('それだけ目方が減るものを、', 'なぜ作り続けたのか。'),
 CARD('減った分だけ、', '別の値打ちが生まれていた。', gold=1),
 shave('硬いのに、削れば', ('ふわりと軽い', 1), k='削り器（模式図） '),
 bowl('生臭い魚だったはずなのに', ('だしは澄んで品がよい', 1), flakes=1),
 PH('chef', text=T('世界の料理人が', '日本のだしに関心を')),
 MAP(WORLD, places=[PL(JAPAN, '日本', 1, col='gold'), PL(BRETAGNE, 'ブルターニュ', -1, col='gold')], routes=[RT([JAPAN, [40, 110], [45, 60], [48, 20], BRETAGNE], None, dashed=1)], note='2016年　フランスに日本の鰹節の工場'),
 PH('brittany', text=T('海を越えた先でも', 'あの煙の香りが')),
 # 02 古い言葉の堅い魚 (53-88)
 CH('02', '古い言葉の堅い魚', '鰹節の始まり'),
 CARD('では、鰹節は', 'いつ生まれたのか。'),
 PH('fish_print2', text=T('カツオとの', '付き合いはとても長い')),
 MAP(JP, places=[PL(HACHINOHE, '青森県八戸', 1, col='gold')], routes=[KURO], note='縄文時代の貝塚からカツオの骨（八戸のあたりから南の地方まで）'),
 PH('coast', text=T('春から秋に', '岸へ寄ってくる魚')),
 PH('kojiki', text=T('奈良時代の古事記', '「堅魚」という言葉')),
 CARD('堅い魚と書いて、', '「かつお」と読む。', gold=1),
 fish(('生のカツオは、少しも堅くない', 1)),
 CARD('干して硬くした姿のほうが', '身近だったから、と考えられている。'),
 PH('ise', text=T('神にささげる品', 'カツオは特別な扱い')),
 PH('ise2', text=T('伊勢の神宮', 'お供えに欠かせない鰹節')),
 roof('神社の屋根に並ぶ', ('鰹木', 1)),
 roof('形が鰹節に似ているから、という説', cmp=1, hi=1),
 PH('shrine_roof', text=T('屋根の上にまで', '名を残すほど大切に')),
 CARD('同じ時代の法律には、都へ納める', '品としてカツオの名が並ぶ。', kicker='奈良時代の律令'),
 items([{'st': 'hadaka', 'label': '堅魚', 'sub': '生の身を干す', 'ss': 30}, {'st': 'boiled', 'label': '煮堅魚', 'sub': '煮てから干す', 'ss': 30}], k='都へ納めたカツオ（模式図）', arrows=False, hi=0, gap=620),
 items([{'st': 'hadaka', 'label': '堅魚', 'sub': '生の身を干す', 'ss': 30}, {'st': 'boiled', 'label': '煮堅魚', 'sub': '煮てから干す', 'ss': 30}], k='都へ納めたカツオ（模式図）', arrows=False, hi=1, gap=620),
 CARD('そして、煮汁を煮詰めた', '調味料まであった。'),
 MAP(JP, places=[PL(NARA, '奈良の都', -1, col='gold'), PL(IZU, '伊豆', 1), PL(SURUGA, '駿河', 1)], routes=[RT([IZU, [34.3, 137.6], [34.4, 136.4], NARA], None, col='gold', dashed=1), RT([SURUGA, [34.6, 137.4], NARA], None, col='gold', dashed=1)], note='海辺の国々から、はるばる奈良の都へ'),
 CARD('だしの文化の遠い祖先が、', 'もう顔をのぞかせている。', gold=1),
 CARD('ただし、これらは', '今の鰹節とは違う。'),
 CARD('煙でいぶした様子も、', 'カビを付けた記録もない。'),
 bushi('hadaka', '干しただけの魚は、硬くなっても', ('澄んだ音まではしない', 1), k='干しただけの魚（模式図）'),
 atl([E712, E720, hi_(E1513)], note='「かつおぶし」の名が確かめられる早い記録'),
 MAP(KYUSHU_S, places=[PL(TANE, '種子島', 1, col='gold'), PL(GAJA, '臥蛇島', -1, col='gold')], routes=[RT([GAJA, [30.2, 130.3], TANE], None, col='gold')], note='1513年　臥蛇島から種子島の家へ届けられた品'),
 PH('sengoku', text=T('戦国の世が', '始まってしばらく')),
 CARD('この頃には煙を使うように', 'なっていたという見方が多い。'),
 PH('sengoku2', text=T('戦に明け暮れた時代', '軽くて腐らない食べ物')),
 CARD('鰹節も', 'その1つだったといわれる。'),
 CARD('「勝つ魚」と', '読める名前。', gold=1),
 PH('castle', text=T('海辺の保存食が', '内陸の城や町へ')),
 PH('edo', text=T(None, 'そして江戸時代')),
 MAP(SW, places=[PL(INAMI, '紀州', 1, col='gold'), PL(USA, '土佐', -1, col='gold')], routes=[RT([INAMI, [33.3, 134.7], [33.0, 134.0], USA], None, col='gold')], note='紀州の漁師の技が土佐へ、カビを付ける工夫も'),
 banz('1822年', '諸国の鰹節を', '相撲の番付のように'),
 banz('上位には', '土佐の名が並んだ', hi=1),
 atl([E712, E720, E1513, E1674, hi_(E1822)], note='干した魚の誕生から1000年以上をかけて'),
 # 03 煙と日なたの半年 (89-130)
 CH('03', '煙と日なたの半年', '本枯節ができるまで'),
 proc1(),
 PH('catch', text=T('まず', 'よいカツオを選ぶ')),
 fish(('脂の多い魚は、鰹節には向かない', 1), fat=1, k='脂の多いカツオ（模式図）'),
 sect('脂が残ると、身がもろく', ('だしも濁る', 1), fat=1, water=.5, k='脂の残った節（模式図）'),
 MAP(JP, routes=[RT([[29.5, 128.5], [32.0, 133.0], [34.5, 139.5], [38.5, 143.0]], '春　初ガツオ（北へ）', col='gold', lat=[36.6, 142.2], ls=28), RT([[40.5, 144.0], [36.5, 142.0], [33.5, 136.5], [31.0, 131.5]], '秋　戻りガツオ（南へ）', col='cream', dashed=1, lat=[31.5, 135.5], ls=28)], note='脂の少ない初ガツオのほうが適している'),
 CARD('刺身とは正反対の', '物差しで魚を見る。'),
 fish('頭と内臓を除き、身をおろす', cut=1, k='身をおろす（模式図）'),
 fish('背と腹に分けて', ('4本の節', 1), cut=1, k='身をおろす（模式図）'),
 pot('湯の中へ静かに並べ、', ('90分ほど', 1)),
 pot(('ぐらぐらと沸かしてはいけない', 1), rolling=1, k='沸かしすぎ（模式図）'),
 pot('身が踊って崩れてしまう', rolling=1, k='沸かしすぎ（模式図）'),
 tub('煮上がった身から', ('骨を1本ずつ抜く', 1)),
 CARD('この仕事は手でなければ', 'うまくいかない。', kicker='鰹節の会社'),
 bushi('boiled', '傷んだ所には、すり身を塗って整える', k='形を整える（模式図）'),
 tub(('水を張った桶の中で', 1), k='骨を抜く（模式図） '),
 CARD('煮た身はもろく、', '持ち上げただけでも割れてしまう。'),
 tub('水に浮かせて支え', ('指先で骨を探る', 1), k='骨を抜く（模式図） '),
 CARD('1本でも残れば、', '後で節がゆがみ、割れる。'),
 CARD('硬さへの道のりは、いちばん', 'やわらかい瞬間を守ることから。', gold=1),
 PH('smoke', text=T(None, '次が煙である')),
 smoke(1, 'ナラやクヌギの', ('堅い薪', 1)),
 CARD('1度に乾かしきることは', 'できない。'),
 sect('表面だけ先に乾くと', ('中の水が閉じ込められる', 1), crust=1, k='表面だけ乾くと（模式図）'),
 smoke(1, '火を止めて休ませ', ('内側の水がにじみ出るのを待つ', 1), rest=1, k='休ませる（模式図）'),
 smoke(2, ('そしてまた火に当てる', 1)),
 smoke(10, ('10回以上くり返す', 1), k='くり返す（模式図）'),
 smoke(10, '煙にさらす時間は', ('合わせて80〜100時間', 1), k='くり返す（模式図）'),
 items([{'st': 'ara', 'label': '荒節'}, {'st': 'hadaka', 'label': '表面を削る'}], '黒く焦げたような荒節', ('表面を削り落とす', 1), k='荒節を削る（模式図）', hi=1, gap=640),
 bushi('hadaka', 'つるりとした', ('裸の節を日に干す', 1), k='裸の節（模式図）'),
 bushi('hadaka', '暖かく湿った部屋で', ('細かな粉をまとう', 1), mold=.8, moldanim=1, k='カビ付け（模式図）'),
 cyc(1, '日なたに出して干し、また部屋へ戻す'),
 cyc(4, '4回以上くり返したものを本枯節と呼ぶ会社も'),
 sun('日に干すときにも', ('気は抜けない', 1)),
 sun('日の動きに合わせて', ('向きを変える', 1), turn=1, k='向きを変える（模式図）'),
 sun('夕方の湿った風の前に', ('屋根の下へ', 1), evening=1, k='取り込む（模式図）'),
 PH('sky', text=T('晴れが続くとは限らない', '空模様を読む目')),
 CARD('日なたと暗い部屋を行き来する間に、', '季節は夏から冬へ。'),
 CARD('海から揚がって仕上がるまで、', 'およそ半年。', gold=1),
 CARD('火加減を間違えても、', '干すのを怠っても、傷んでしまう。'),
 proc2(hi=1, note='長い手順の真ん中に、カビを生やすという奇妙な1歩'),
 CARD('普通なら捨ててしまう所で、', 'なぜ先へ進めたのか。', gold=1),
 # 04 カビの仕事 (131-159)
 CH('04', 'カビの仕事', '科学が解き明かしたこと'),
 PH('lab', text=T('現代の科学が', 'カビの働きを解き明かす')),
 PH('mold_micro2', text=T('カビも生き物', '水がなければ生きられない')),
 sect('表面に根を張ったカビが', ('そこにある水を使って育つ', 1), mold=1, k='カビの働き（模式図）'),
 sect('表面が乾けば、', ('奥の水が外側へ移る', 1), seep=1, k='水が外へ（模式図）'),
 sect(('それをまたカビが使う', 1), mold=1, seep=1, k='カビの働き（模式図） '),
 sect('煙と火では抜けなかった', ('芯の水が引き出される', 1), mold=1, seep=1, water=.5, k='芯の水（模式図）'),
 CARD('カビはもう1つ、', '大事な仕事をする。'),
 sect(('脂を分解する', 1), fat='break', mold=1, water=.3, k='脂を分解（模式図）'),
 bowl('脂はだしを濁らせ', ('臭いのもとに', 1), cloudy=1, k='脂の残っただし（模式図）'),
 bowl('だしは澄み', ('香りは穏やかに', 1), flakes=1),
 CARD('どんなカビでも', 'よいわけではない。'),
 PH('lab2', text=T('今の工場では', '優良なカビだけを育てる')),
 PH('lab3', text=T('湿り気と温度を整えた部屋', 'ほかのカビが入らぬよう')),
 bushi('kare', 'よいカビが先に', ('表面を覆う', 1), mold=.8, moldanim=1, hi=1, k='よいカビ（模式図）'),
 CARD('カビで', 'カビを防いでいる。', gold=1),
 CARD('カビの育ち方は、', '仕事の進み具合を知らせる目印。'),
 cyc(2, '最初が一番カビ、次が二番カビ', k='カビの呼び名（模式図）'),
 cyc(4, ('やがてカビは付かなくなる', 1), k='カビの呼び名（模式図）'),
 sect('中の水が減り', ('もう育つことができない', 1), water=.12, k='乾いた節（模式図）'),
 CARD('小さな生き物の顔色を', 'うかがいながらの仕事。'),
 CARD('鰹節の硬さは、', '力で押し固めたものではない。', gold=1),
 AZ('chain', '水を抜いたもの', steps=DRY, dt=.4),
 bushi('kare', '水が去った後に', ('縮んだ身だけが残る', 1), mold=.5, k='本枯節（模式図） '),
 CARD('香りや味が生まれる仕組みには、', 'まだわからないことも多い。'),
 PH('edo_people', text=T('江戸の人々は', 'カビの働きを知らなかった')),
 CARD('それでも', '正しい道を選び取っている。'),
 CARD('どうしてそんなことが', 'できたのか。', gold=1),
 th4(),
 # 05 紀州の漁師 (160-184)
 CH('05', '紀州の漁師', '説 1'),
 th4('説 1', hi=0),
 P('inami', INAMI, (9000, 7000), text=T('今の和歌山県印南町', '角屋甚太郎がいたと伝わる')),
 MAP(SW, places=[PL(INAMI, '紀州', 1, col='gold')], routes=[RT([INAMI, [33.3, 134.7], [32.7, 133.9], TOSA_OFF], '黒潮に乗って土佐の沖へ', col='gold', lat=[32.3, 134.4], ls=28)], note='江戸時代の初め　紀州の漁師'),
 MAP(SW, places=[PL(INAMI, '紀州', 1, col='gold'), PL(USA, '土佐の宇佐', -1, col='gold')], routes=[RT([INAMI, [33.3, 134.7], [33.0, 134.0], USA], '1674年', col='gold', lat=[33.0, 134.6], ls=30)], note='煙でいぶして乾かす方法を伝えたとされる'),
 CARD('今の作り方の始まりを、', '1674年の紀州の漁師に結びつける。', kicker='農林水産省の資料'),
 PH('rain', text=T('日に干すだけでは', '雨が続けば魚は傷む')),
 smoke(3, '煙でいぶせば、', ('天気に左右されない', 1), max=0, k='煙でいぶす（模式図）'),
 CARD('しかも煙には、', '腐るのを防ぐ働きもある。'),
 PH('boats', text=T('海の上と浜を行き来する', '漁師が欲しかった技')),
 PH('beach', text=T(None, '雨の浜を思い浮かべてみたい')),
 PH('rain2', text=T('軒下のカツオに', 'また雨のしぶき')),
 CARD('このままでは', '全部だめになる。'),
 smoke(2, '囲炉裏の上に', ('竹の棚を渡し、魚を移す', 1), max=0, k='囲炉裏の上の棚（模式図・想像）'),
 PH('fire', text=T(None, '薪の煙が目にしみる')),
 bushi('ara', '飴色に変わり', ('爪も立たないほど硬く', 1), k='いぶした魚（模式図・想像）'),
 CARD('甚太郎の技は、長く', '紀州の人々の間で守られた。', kicker='伝承'),
 CARD('よその浜に知られれば、', '商売の強みが失われる。'),
 MAP(JP, routes=[KURO], places=[PL(INAMI, '紀州', 1, col='gold'), PL(USA, '土佐', -1, col='gold')], note='技は潮の流れに乗るように広まった'),
 PH('tosa', text=T('土佐のカツオの町', '紀州の漁師の足跡の上に')),
 WK(1, '紀州の漁師', 'この説には食い違いが多い。'),
 CARD('カビ付けまで甚太郎とする話も、', '2代目の工夫とする話もある。'),
 CARD('活躍した時期も、', '資料によって幅がある。'),
 atl([hi_(E1513), E1674], note='「かつおぶし」の名は、150年以上も前の記録に'),
 CARD('1人の発明とするには、', '話が少し整いすぎている。', gold=1),
 # 06 南の海から来た煙 (185-209)
 CH('06', '南の海から来た煙', '説 2'),
 th4('説 2', hi=1),
 MAP(IND, places=[PL(MALDIVES, 'モルディブ', 1, col='gold'), PL(KYUSHU, '日本', 1)], routes=[RT([KYUSHU, [20, 120], [8, 108], [4, 98], [6, 86], MALDIVES], '約7000キロ', col='cream', dashed=1, noarrow=1, lat=[12, 89], ls=28)], note='インド洋の島国'),
 PH('maldives', text=T('モルディブでは昔から', 'カツオを煮ていぶし干す')),
 CARD('形も作り方も、', '鰹節と驚くほどよく似ている。'),
 PH('ibn', text=T('1343年　モロッコの旅行家', 'イブン・バットゥータ')),
 CARD('その品の輸出について', '書き残していると紹介している。', kicker='鰹節の歴史をたどった日本の研究者'),
 MAP(IND, places=[PL(MALDIVES, 'モルディブ', 1, col='gold'), PL(CALICUT, 'インド', 1), PL(GALLE, 'スリランカ', 1), PL(MALACCA, 'マラッカ', 1)],
     routes=[RT([MALDIVES, CALICUT], None, col='gold', dashed=1), RT([MALDIVES, GALLE], None, col='gold', dashed=1), RT([MALDIVES, [5, 90], [5, 97], MALACCA], None, col='gold', dashed=1)], note='インドやスリランカ、マラッカまで（研究者の紹介による）'),
 MAP(IND, places=[PL(MALDIVES, 'モルディブ', 1, col='gold'), PL(CALICUT, 'インド', 1), PL(GALLE, 'スリランカ', 1), PL(MALACCA, 'マラッカ', 1), PL(NAHA, '琉球', 1, col='gold')],
     routes=[RT([MALDIVES, CALICUT], None, col='gold', dashed=1), RT([MALDIVES, GALLE], None, col='gold', dashed=1), RT([MALDIVES, [5, 90], [5, 97], MALACCA], None, col='gold', dashed=1), RT([NAHA, [18, 117], [6, 106], MALACCA], '琉球の船', col='cream', lat=[16, 114], ls=26)], note='後に琉球の船が盛んに通った港'),
 PH('market', text=T(None, '港の市場を想像してみよう')),
 PH('spice', text=T('香辛料の袋の間に', '黒く硬い棒のようなもの')),
 PH('ryukyu_ship', text=T('琉球から来た船乗り', '1本を手に取る')),
 bushi('ara', '焚き火の匂いの奥に', ('知っている魚の匂い', 1), k='黒く硬い棒（模式図・想像）'),
 shave('削って', ('煮るのだ', 1), k='削り器（模式図）  '),
 PH('ship', text=T('揺れる船の底に', 'しまい込んだ')),
 MAP(KYUSHU_S, places=[PL(TANE, '種子島', 1, col='gold'), PL(GAJA, '臥蛇島', -1, col='gold')], note='早くに名が現れるのは、九州の南の島'),
 MAP(IND, places=[PL(KYUSHU, '九州の南', 1, col='gold'), PL(NAHA, '琉球', 1)], routes=[RT([MALACCA, [6, 106], [18, 117], NAHA, [29.5, 129.8]], '海の道', col='gold', lat=[22, 121], ls=28)], note='海の道の入口にあたる'),
 PH('voyage', text=T('長い航海の', '願ってもない食料')),
 CARD('腐らず、かさばらず、', 'どの港でも売れる。'),
 CARD('品物が動けば、', '作り方の噂も一緒に動く。'),
 PH('port', text=T('海の道は', '絹や香辛料だけでなく')),
 WK(2, '南の海から来た煙', 'しかし弱点もある。', ''),
 CARD('途中の土地から、鰹節を作っていた', 'はっきりした証拠は見つかっていない。'),
 CARD('カツオが捕れて薪のある浜なら、', '同じ工夫が別々に生まれてもおかしくない。'),
 CARD('似ているからといって、', '親子とは限らない。', gold=1),
 # 07 船の中の偶然 (210-238)
 CH('07', '船の中の偶然', '説 3'),
 th4('説 3', hi=2),
 PH('tosa2', text=T('江戸時代の土佐', '鰹節の大きな産地')),
 MAP(JP, places=[PL(USA, '土佐', -1, col='gold'), PL(OSAKA, '大坂', 1), PL(EDO, '江戸', 1)], routes=[RT([USA, [33.2, 134.6], [34.1, 135.0], OSAKA], None, col='gold', dashed=1), RT([USA, [33.0, 135.0], [33.6, 136.9], [34.6, 138.8], [35.2, 139.7], EDO], None, col='gold', dashed=1)], note='買い手の多い大坂や江戸は遠い'),
 PH('cargo', text=T('船で何日も揺られ', '節にカビが生える')),
 CARD('荷を開けた商人は、', 'さぞがっかりしたに違いない。'),
 shave('カビを払って削ってみると', ('思いのほか味がよい', 1), k='削り器（模式図）   '),
 bowl('生臭さが消え', ('だしも澄んでいる', 1), flakes=1, k='だし（模式図） '),
 CARD('それならば、いっそ', '先によいカビを付けてしまえばいい。'),
 bushi('kare', 'よいカビが覆えば', ('悪いカビの生える隙がない', 1), mold=.8, moldanim=1, k='先にカビを付ける（模式図）'),
 CARD('困りごとを', '逆手に取ったという話。'),
 PH('kura', text=T(None, '蔵の薄暗がりを描いてみたい')),
 PH('kura2', text=T('番頭が箱のふたを開け', 'ため息をつく')),
 bushi('kare', '節は一面', ('粉をふいたよう', 1), mold=1, k='カビをまとった節（模式図・想像）'),
 shave('捨てる前に', ('1本だけ', 1), k='削り器（模式図）    '),
 bowl('湯気の中から', ('立ちのぼった香り', 1), flakes=1, k='だし（模式図）  '),
 CARD('「もう1本、', '削ってみろ。」', gold=1),
 CARD('その声は、', 'さっきとは違う響きを帯びていた。'),
 proc2(hi=[0, 1, 2], note='土佐で、削った節にカビを付け、しっかり日に干す方法が生まれた'),
 MAP(JP, places=[PL(USA, '土佐', -1, col='gold'), PL(BOSO, '房総', 1), PL(IZU, '伊豆', -1)], routes=[RT([USA, [33.0, 135.0], [33.7, 137.2], IZU], None, col='gold'), RT([USA, [33.0, 135.0], [33.8, 137.6], [34.5, 139.6], BOSO], None, col='gold')], note='この作り方は、やがて房総や伊豆へ'),
 PH('brew', text=T('麹を使って', '酒や味噌を作ってきた国')),
 PH('koji', text=T('カビの中には', '人の役に立つものがいる')),
 CARD('白くふわりと生えたカビを見ても、', 'すぐに捨てずに匂いを確かめる。'),
 CARD('失敗の中の宝に', '気づけたのかもしれない。', gold=1),
 WK(3, '船の中の偶然', 'この説にも疑いは残る。', 'とはいえ、'),
 CARD('偶然おいしくなったという話は、', '食べ物の始まりにつきもの。'),
 CARD('書き留めた確かな記録が', 'あるわけではない。'),
 CARD('たまたま生えたカビが、', 'いつもよいカビだったとは思えない。'),
 CARD('偶然を技に変えるまでには、', 'もっと長い試行錯誤があったはず。'),
 # 08 江戸の舌が育てた (239-271)
 CH('08', '江戸の舌が育てた', '説 4'),
 th4('説 4', hi=3),
 PH('edo_town', text=T('鰹節を完成させたのは', '江戸の町の好み')),
 PH('edo_town2', text=T('100万人が暮らしたとも', '大きな町、江戸')),
 PH('restaurant', text=T('料理屋が増え', '醤油やみりんに負けないだし')),
 MAP(JP, places=[PL([43.0, 141.3], '北の海', 1), PL(OSAKA, '上方', -1, col='gold')], routes=[RT([[42.6, 140.2], [41.0, 139.6], [39.0, 139.4], [37.5, 138.2], [35.6, 134.8], [34.2, 131.0], [33.95, 131.7], [34.3, 133.5], OSAKA], '昆布', col='teal', lat=[38.6, 137.6], ls=30)], note='上方では、北の海から船で運ばれた昆布'),
 MAP(JP, places=[PL([43.0, 141.3], '北の海', 1), PL(OSAKA, '上方', -1, col='gold'), PL(EDO, '江戸', 1, col='gold')], routes=[RT([[42.6, 140.2], [41.0, 139.6], [39.0, 139.4], [37.5, 138.2], [35.6, 134.8], [34.2, 131.0], [33.95, 131.7], [34.3, 133.5], OSAKA], '昆布', col='teal', lat=[38.6, 137.6], ls=30)], note='江戸には届きにくく、値も張った'),
 CARD('その代わりに力を発揮したのが、', '鰹節だった。', gold=1),
 PH('samurai', text=T('武士の町', 'であったことも味方した')),
 CARD('「勝つ男」と書いて、', '「かつお」と読ませる。', gold=1),
 PH('gift', text=T('縁起のよい', '贈り物として')),
 CARD('値が高くても売れるなら、', '作り手は手間を惜しまない。'),
 cyc(3, 'カビ付けを1度から2度、2度から3度へ', k='カビ付けの回数（模式図）'),
 PH('nihonbashi', text=T(None, '日本橋の店先に立ってみよう')),
 bushi('kare', '2本の節を軽く打ち合わせ', ('耳を寄せる', 1), mold=.6, tap=1, k='音を聞く（模式図） '),
 bushi('kare', '高く澄んだ音の品だけを', ('客の前に', 1), mold=.6, tap=1, k='音を聞く（模式図） '),
 PH('shop', text=T('客もまた手に取り', '重さと色を確かめる')),
 PH('smokehut', text=T('遠い浜の煙小屋にも', '緊張が走った')),
 CARD('手間をかけた節が高く売れれば、', '産地どうしの競争も熱を帯びる。'),
 banz('番付の刷り物が', '出回った'),
 banz('上位に載れば', '浜の誇りに', hi=1),
 PH('readers', text=T('町の人々が眺めた1枚の紙', '浜の仕事を押し上げた')),
 WK(4, '江戸の舌が育てた', 'この説の弱い所は、始まりを語れないこと。', ''),
 CARD('町の好みは、すでにある技を', '磨くことはできる。'),
 CARD('煙もカビも、', '江戸の客が注文したわけではない。'),
 CARD('誰かが先に差し出したものを、', '町が選んで育てた。', gold=1),
 th4(hi=[0, 1]),
 th4(hi=[2, 3]),
 th4(hi=[0, 1, 2, 3]),
 atl([E1513, E1674, hi_(E1822)], note='煙の話とカビの話は、違う時代の出来事なのかもしれない'),
 CARD('その継ぎ目を埋める', '手がかりは乏しい。'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 今も続く煙の町 (272-315)
 CH('09', '今も続く煙の町', '鰹節のいま'),
 PH('smoketown', text=T('鰹節の町は', '今も煙の匂いに')),
 MAP(JP, places=[PL(MAKURA, '枕崎', -1, col='gold'), PL(YAMAGAWA, '山川', 1, col='gold'), PL(YAIZU, '焼津', 1, col='gold')], note='鹿児島県の枕崎と山川、静岡県の焼津'),
 BARS('全国の生産量（鰹節の会社の研究者による）', [('枕崎・山川・焼津', 90, '9割以上', True), ('ほかの産地', 10, '', False)], max=100),
 PH('smokehouse', text=T('薪を積んだ小屋', '細く立ちのぼる煙')),
 P('yamagawa', YAMAGAWA, (6500, 5000), text=T('指宿市の山川', '本枯節で知られる')),
 BARS('全国の本枯本節（農林水産省の資料による）', [('山川', 70, '7割以上', True), ('ほかの産地', 30, '', False)], max=100),
 MAP(SW | {'c': [32.4, 132.0], 'w': 8}, places=[PL(KOCHI, '高知', 1), PL(EHIME, '愛媛', -1), PL(YAMAGAWA, '山川', 1, col='gold')], routes=[RT([KOCHI, [32.6, 132.8], [31.6, 131.6], YAMAGAWA], None, col='gold', dashed=1), RT([EHIME, [33.0, 132.0], [31.9, 131.4], YAMAGAWA], None, col='gold', dashed=1)], note='明治から大正にかけて、漁師が移り住み製法を伝えた'),
 MAP(JP, places=[PL(INAMI, '紀州', 1, col='gold'), PL(USA, '土佐', 1, col='gold'), PL(YAMAGAWA, '山川', 1, col='gold')], routes=[RT([INAMI, [33.0, 134.0], USA], None, col='gold'), RT([USA, [32.6, 132.8], [31.6, 131.6], YAMAGAWA], None, col='gold', t=1.2)], note='紀州から土佐へ、さらに南へ'),
 CARD('2025年、「指宿鰹節」が', '国の地理的表示に登録。', kicker='地理的表示（GI）', gold=1),
 CARD('産地の名を守るための', '制度である。'),
 P('usa', USA, (9000, 7000), text=T('かつて番付の上位の土佐', '作り手はごくわずかに')),
 shave('家で鰹節を削る人も', ('めっきり減った', 1), k='削り器（模式図）     '),
 CARD('便利な小袋や液体のだしが、', '台所の音を静かにしていった。'),
 CARD('それでも、', '仕事の芯は変わらない。', gold=1),
 smoke(6, 'はぜる音と煙の色で', ('火加減を決める', 1), max=0, k='火を見る（模式図）'),
 sun('手に取った軽さで', ('乾き具合を知る', 1), k='日に干す（模式図） '),
 bushi('kare', '表面の色が', ('わずかに変わるのを待つ', 1), mold=.7, moldanim=1, k='カビの部屋（模式図）'),
 CARD('育てるカビが選び抜かれても、', '待つ時間は昔と同じだけかかる。'),
 PH('frozen', text=T('輸入の冷凍カツオ', '薪を割る人も少なく')),
 CARD('昔のままでは', '続けられないことも多い。'),
 items([{'st': 'kare', 'mold': .6, 'label': ''}, {'st': 'kare', 'mold': .8, 'label': ''}, {'st': 'kare', 'mold': .7, 'label': ''}], '全国の品評会に', ('自慢の節', 1), k='品評会（模式図）', arrows=False),
 items([{'st': 'kare', 'mold': .6, 'label': '形'}, {'st': 'kare', 'mold': .8, 'label': '色つや'}, {'st': 'kare', 'mold': .7, 'label': '香り'}], k='品評会（模式図）', arrows=False, hi=[0, 1, 2]),
 CARD('見る人が見れば、', '誰の手がどれだけかかったかまで。'),
 banz('競い合う心は', '番付の時代から'),
 bowl('今夜の', ('味噌汁にも', 1), miso=1, k='味噌汁（模式図）'),
 bowl('黒潮を泳いだ魚と', ('山のナラの煙', 1), miso=1, k='味噌汁（模式図）'),
 bowl('名もない', ('カビの働きも', 1), miso=1, k='味噌汁（模式図）'),
 PH('meal', text=T(None, 'ひと口すすって、ほっと息をつく')),
 CARD('その一瞬のために、', '半年という月日が使われてきた。', gold=1),
 CARD('すごいと', '声高に言うことはない。'),
 CARD('毎朝の汁物は、', '感心されるためのものではない。'),
 CARD('いつもの味だと思ってもらえることが、', '何よりの褒め言葉なのかもしれない。'),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=0),
 th4('あなたはどの説？', hi=1),
 th4('あなたはどの説？', hi=2),
 th4('あなたはどの説？', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'コメント欄で'),
 COMMENT('朝の思い出やご家庭のだしの味も', 'ぜひお聞かせください'),
 shave('戸棚の奥の古い削り器を', ('久しぶりに', 1), k='削り器（模式図）      '),
 shave(('しゅっという音とともに', 1), k='削り器（模式図）      '),
 COMMENT('高評価とチャンネル登録を', 'お願いいたします'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]

# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
EXTRA = {}
BGCLIP = {}
CHBG = {}
RP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py')
if os.path.exists(RP): exec(open(RP, encoding='utf-8').read())
def pick(role):
    k = R.get(role, role)
    seen = set()
    while k in R and R[k] != k and k not in seen: seen.add(k); k = R[k]
    return k
for n, role in EXTRA.items():
    c = S[n - 1]
    if '_role' in c: c['_role'] = role; continue
    if '_clip' in c: continue
    assert c['layout'] == 'card', (n, c['layout']); ls = [l if isinstance(l, str) else l[0] for l in c['lines']]
    S[n - 1] = PH(role, text=T(*ls[:2]) if len(ls) > 1 else T(None, ls[0]))
miss = []
for i, s in enumerate(S):
    if '_role' in s:
        role = s.pop('_role'); k = pick(role); z0, z1 = s.pop('z0'), s.pop('z1')
        if k in A: S[i] = PF(k, z0, z1, stamp=STAMP.get(k), **s)
        elif 'clip:' + k in A: S[i] = CLIP(k, stamp=STAMP.get(k), **s)   # a picture role filled by moving film
        else: miss.append((i + 1, role)); S[i] = CARD(*(s['text'].get(f) for f in ('kicker', 'title') if s['text'].get(f)), bg=None)
    elif '_clip' in s:
        role = s.pop('_clip'); k = pick(role)
        if 'clip:' + k in A: S[i] = CLIP(k, stamp=STAMP.get(k), **s)
        else: miss.append((i + 1, 'clip ' + role)); S[i] = CARD(*(s['text'].get(f) for f in ('kicker', 'title') if s['text'].get(f)))
    if S[i].pop('_chbg', None):
        k = pick(CHBG.get(S[i]['num'], ''))
        S[i]['bg'] = {'clip': k, 'a': .4} if 'clip:' + k in A else (B(k, None, FULL(k), .4) if k in A else None)
if miss: print('no picture for', miss)
# cards over moving film (owner's note: real footage, not only stills) — line number → clip role
for n, role in BGCLIP.items():
    if S[n - 1]['layout'] not in ('card', 'rows', 'bars'): print('bgclip skip', n, S[n - 1]['layout']); continue
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {21: '01', 53: '02', 89: '03', 131: '04', 160: '05', 185: '06', 210: '07', 239: '08', 272: '09'}
for n, num in CHK.items(): assert S[n - 1].get('num') == num, (n, num, S[n - 1])

# a card without a picture of its own shows the last picture faintly behind it (owner's note: brighter, more pictures)
last = None
for s in S:
    if s.get('layout') == 'photo': last = B(s['img'], s.get('at'), s['span'][0], .3)
    elif s.get('layout') == 'clip': last = {'clip': s['clip'], 'a': .34}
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
    if s.get('bg') and 'img' in s['bg'] and s['bg'].get('at') is None: s['bg'] = dict(s['bg'], at=ctr(s['bg']['img']))
    return s
for i, (s, l) in enumerate(zip(S, lines)):
    s = S[i] = resolve(dict(s))
    for k in [k for k, v in s.items() if v is None]: s.pop(k)
    if s.get('layout') == 'photo':
        assert s['img'] in A, s['img']
        s['span'] = [fit(s['img'], v) for v in s['span']]
    if s.get('layout') == 'clip': assert 'clip:' + s['clip'] in A, s['clip']
    if s.get('bg') and 'img' in s['bg']: s['bg'] = dict(s['bg'], span=fit(s['bg']['img'], s['bg']['span']))
    imgs = [i for i in [s.get('img'), s.get('clip')] + ([s['bg'].get('img') or s['bg'].get('clip')] if s.get('bg') else []) if i]
    if imgs:
        c = credit(imgs); keep = s.get('source', '')
        s['source'] = (keep + '・' + c) if keep and not keep.startswith('出典：国土地理院') else c
    t = say(l['id'], l['text'])
    if t != l['text']: s['say'] = t
ALWAYS = {'timeline', 'bars', 'aizome', 'katsuo'}
def same_picture(a, b):
    if a['layout'] != b['layout']: return False
    if a['layout'] == 'photo': return a['img'] == b['img']
    if a['layout'] == 'clip': return a['clip'] == b['clip']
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
used = sorted({PHOTO[s['img']] for s in S if s.get('img') in PHOTO} | {PHOTO[s['bg']['img']] for s in S if s.get('bg') and s['bg'].get('img') in PHOTO})
CLIPCRED = '、'.join(sorted({PHOTO[k].replace('映像：', '') for k in {s.get('clip') for s in S} | {s['bg'].get('clip') for s in S if s.get('bg')} if k in PHOTO})) or '—'
artists = sorted({re.sub(r'^(画像|写真)：(.*?)・.*', r'\2', c) for c in used if '：' in c and '・' in c and not c.startswith('画像：メトロ')})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '鰹節はなぜ硬いのか', 'title_en': 'Why Is Katsuobushi So Hard?', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、鰹節づくりそのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   'カツオ・鰹節・削り器・煮る・骨抜き・いぶす・断面・カビ付け・日干し・屋根・番付・椀の図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
