#!/usr/bin/env python3
"""Scene assignment for 紀州備長炭 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (binchotan is this film's addition: burning vs charring, the kiln in cross-section and its stages, black vs white charcoal,
the struck sound, the charcoal xylophone, the hardness scale, gas vs charcoal grilling, straightening a trunk, temperature bands, the yield, wood cells shrinking,
carbon tidying up and conducting, pores, coppicing, the four factors, a hibachi — all schematics without figures; aizome (chain) is reused).
Pictures and film: public domain / CC0 only; chosen by role (roles.py)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say
GSI_KEYS = ()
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

def PH(role, z0=1.0, z1=.86, **kw):
    if 'caption' in kw: kw['text'] = dict(kw['text'], caption=kw.pop('caption'))
    return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def MP(view, kicker=None, pins=(), caption=None, **kw):
    pl = []
    for p in pins:
        p = dict(p); hi = p.pop('hi', None); pl.append(dict(p, col='gold') if hi else p)
    return MAP(view, places=pl, note=(kicker or '') + ('　' + caption if caption else ''), **kw)
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}


def BC(mode, kicker=None, **kw): return {'layout': 'binchotan', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def bn(hi=None, *l): return BC('burn', '燃やすか、蒸し焼きにするか（模式図）', hi=hi, labels=one(l))
def kl(stage, *l, **kw): return BC('kiln', '炭窯の断面（模式図）', stage=stage, labels=one(l), **kw)
def two(hi=None, *l): return BC('two', '黒炭と白炭（模式図）', hi=hi, labels=one(l))
def rg(hi=None, *l, **kw): return BC('ring', '炭を打ち合わせると（模式図）', hi=hi, labels=one(l), **kw)
SOUND = dict(names=['濁った音', '澄んだ音'], words=['ごつっ', 'キーン'], subs=['どこかに、ひびが隠れているかも', '中まで締まっている'])
def rs(hi=None, *l): return BC('ring', '音で選り分ける（模式図）', hi=hi, labels=one(l), **SOUND)
def ko(*l, **kw): return BC('koto', '炭琴（模式図）', labels=one(l), **kw)
def hd(*l, **kw): return BC('hard', '炭の硬さを比べる物差し（模式図）', labels=one(l), **kw)
def gr(hi=None, *l): return BC('grill', '焼き上がりの違い（模式図）', hi=hi, labels=one(l))
def st(*l, **kw): return BC('straight', 'ウバメガシの幹（模式図）', labels=one(l), **kw)
def tp(hi=None, *l, **kw): return BC('temp', '炭を焼く温度（目安）', hi=hi, labels=one(l), **kw)
def yd(*l, **kw): return BC('yield', '木から炭へ（模式図）', labels=one(l), **kw)
def ce(*l, **kw): return BC('cells', '木の造り（模式図）', labels=one(l), **kw)
def cb(*l, **kw): return BC('carbon', '炭の中の炭素（模式図）', labels=one(l), **kw)
def pr(*l, **kw): return BC('pores', '炭の中の穴（模式図）', labels=one(l), **kw)
def cp(kind='select', *l, **kw): return BC('coppice', 'ウバメガシの株（模式図）', kind=kind, labels=one(l), **kw)
def fr(hi=None, *l): return BC('four', '木と火と土と人（模式図）', hi=hi, labels=one(l))
def hb(item='warm', *l, **kw): return BC('hibachi', '火鉢（模式図）', item=item, labels=one(l), **kw)

TH4 = [{'k': '説 1', 'name': '海辺の\n硬い木'}, {'k': '説 2', 'name': 'ねらしの\n炎'}, {'k': '説 3', 'name': '海を渡った\n窯'}, {'k': '説 4', 'name': '江戸が\n求めた火'}]
def th4(kicker='何がこの炭を硬くしたのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
N4 = ['海辺の硬い木', 'ねらしの炎', '海を渡った窯', '江戸が求めた火']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
STEPS = [{'label': '切る', 'sub': 'ウバメガシ', 'col': '#8B5E3C'}, {'label': '伸ばす', 'sub': '楔で真っすぐ', 'col': '#D8B98A'}, {'label': '並べる', 'sub': '熱い窯に立てる', 'col': '#8A5A3A'},
         {'label': '蒸し焼き', 'sub': '煙を読む', 'col': '#5A4A40'}, {'label': 'ねらし', 'sub': '1000度以上へ', 'col': '#F2A040'}, {'label': '消す', 'sub': '灰と土の粉', 'col': '#BDB8AE'}]
def steps(hi=None, note=None, **kw): return AZ('chain', '備長炭ができるまで（およそ10日）', steps=STEPS, hi=hi, dt=.22, note=note, **kw)
def TLX(axis, step, events, fmt, note=None, kicker='炭の歩み'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
AYA = ev(-200, '弥生時代', '鉄の道具に木炭', 1); AAS = ev(600, '飛鳥時代', '豪族の屋敷で炭', -1); ANA = ev(752, '奈良時代', '東大寺の大仏', 1); AHE = ev(1000, '平安時代', '枕草子', -1)
AED = ev(1700, '江戸時代', '備長炭が完成したと伝わる', 1)
ALLA = [AYA, AAS, ANA, AHE, AED]
def tla(*which, note=None): return TLX([-300, 2100], 300, [hi_(e) if e in which else e for e in ALLA], 'bc', note)
BGE = ev(1700, '元禄のころ', '長左衛門と備長炭の名', 1); BCH = ev(1792, '4人の長左衛門', '1730〜1854年', -1); B74 = ev(1974, '県の無形民俗文化財', '紀州備長炭を焼く技', 1)
B14 = ev(2014, '高知が全国1位', '白炭の生産量', -1)
ALLB = [BGE, BCH, B74, B14]
def tlb(*which, note=None): return TLX([1650, 2050], 50, [hi_(e) if e in which else e for e in ALLB], 'year', note)
CKU = ev(806, '空海が伝えた？', '平安時代の初め（伝承）', 1); CED = ev(1700, '備長炭の完成', '江戸時代と伝わる', -1)
def tlc(note=None): return TLX([700, 1800], 100, [hi_(CKU), hi_(CED)], 'year', note)
JPV = {'c': [34.6, 137.0], 'w': 10}
KISHU = {'c': [34.0, 135.6], 'w': 4.5}
SHIK = {'c': [33.8, 135.0], 'w': 5}
EASIA = {'c': [33.0, 122.0], 'w': 34}
TANABE = [33.73, 135.38]; KOYA = [34.213, 135.585]; KUMANO = [33.84, 135.77]; WAKAYAMA = [34.23, 135.17]; MUROTO = [33.29, 134.15]; KOCHI = [33.56, 133.53]
EDO = [35.684, 139.774]; NARA = [34.689, 135.840]; CHANGAN = [34.26, 108.94]
S = [
 # はじめに (1-23)
 PH('hero', text=T('木を焼いただけの炭が', 'なぜ鐘のように鳴るのか')),
 rg(None, '2本の炭を、軽く打ち合わせてみる', only='shiro'),
 rg(None, 'こつん、という鈍い音ではない', only='shiro'),
 rg(None, ('金属のような、高い響き', 1), only='shiro'),
 PH('smith', text=T('目を閉じて聞けば', '鉄の棒を叩いたよう')),
 PH('kishu', text=T('和歌山県', '紀州備長炭')),
 MP(KISHU, '和歌山県', pins=[PL(TANABE, '田辺', 1, hi=1), PL(WAKAYAMA, '和歌山', -1), PL(KOYA, '高野山', 1)], caption='黒ではなく、白い炭と呼ばれる'),
 bn(0),
 bn(0, '燃え残っても、もろい炭になるだけのはず'),
 CL('kiln_clip', text=T('ところがこの炭は', '焼けば焼くほど固く締まる')),
 CARD('割れた断面は', '磨いたような光沢さえ放つ'),
 ko(),
 PH('paris', text=T('その名は', '海を越えた')),
 PH('paris2', text=T('フランスのパリ', '備長炭の名を掲げた料理店')),
 PH('newyork', text=T('ニューヨークの名高い店でも', 'この炭で焼く料理')),
 CL('mountain_clip', text=T('遠い国の料理人が', '日本の山奥で焼かれた炭の名を')),
 CARD('だが、わからないことがある。'),
 tp('shiro', cap='温度計もない時代に、1000度を超える炎を'),
 CARD('この技を完成させたのは', '誰だったのか'),
 PH('hero2', text=T('今回は', '木が石のように変わる謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 白い炭と黒い炭 (24-59)
 CH('01', '白い炭と黒い炭', '炭とは何か'),
 PH('charcoal1', text=T('まず', '炭とは何か')),
 bn(0),
 bn(1),
 bn(1, ('炭素を多く含んだ、黒い塊', 1)),
 bn(1, ('これが木炭', 1)),
 two(),
 two(None, ('黒炭と白炭', 1)),
 kl('kuro'),
 tp('kuro', cap='黒炭は400〜700度ほど（林野庁の資料）'),
 PH('tea', text=T('柔らかくて火がつきやすい', '茶の湯の炭にも')),
 PH('hibachi_old', text=T('昔の家の', '火鉢やこたつにも')),
 kl('nerashi'),
 kl('out'),
 kl('out', pile=True),
 kl('out', pile=True, cap='粉がついて白っぽく見える', sub='だから、白炭'),
 two(1, ('備長炭は、白炭の代表', 1)),
 rg(),
 rg(0),
 rg(1),
 ko(),
 rg(None, '同じ木の炭でありながら、まるで別の物'),
 hd(),
 hd(),
 hd(cap='鋼にはわずかに届かない'),
 PH('forest1', text=T('もとは山に生えていた木', 'にわかには信じがたい数字')),
 CARD('火のつき方も違う。'),
 CL('ember_clip', text=T('備長炭は', '火がつきにくい')),
 CARD('せっかちな人には', '向かない炭である。'),
 CL('ember_clip2', text=T('一度おこれば', '安定した火が長く続く')),
 PH('eel', text=T('うなぎ屋や焼き鳥の職人', '団扇1本で火加減を')),
 gr(),
 gr(0),
 gr(1),
 gr(1, ('外はぱりっと、中はふっくら', 1)),
 PH('food_stall', text=T('店先で足を止めさせる', 'あの香ばしさ')),
 # 02 大仏と炭焼き (60-82)
 CH('02', '大仏と炭焼き', '炭の歴史'),
 PH('history1', text=T('日本人は', 'いつから炭を焼いてきたのか')),
 tla(AYA, note='林野庁の解説より'),
 CL('smith_clip', text=T('鉄を溶かし、打ち直すには', 'ただの薪では火が足りない')),
 CL('smith_clip2', text=T('強く安定した火を求める気持ちが', '炭焼きの技を育てた')),
 tla(AAS),
 tla(ANA),
 CL('daibutsu_clip', text=T('大仏の鋳造で', '炭を焼く技も大きく進んだ')),
 tla(AHE),
 PH('makura', text=T('白い灰ばかりの火鉢は', 'みっともない（枕草子）')),
 PH('makura2', text=T(None, '学校で習ったかたも多いだろう')),
 CARD('では、備長炭は', 'いつ生まれたのか'),
 tlb(BGE, note='和歌山県の資料：江戸時代に完成したと伝わる'),
 MP(KISHU, '紀州・田辺', pins=[PL(TANABE, '田辺', 1, hi=1), PL(WAKAYAMA, '和歌山', 1)], caption='元禄のころの話'),
 PH('merchant', text=T('炭を扱った商人', '備中屋長左衛門')),
 CARD('備中屋の「備」', '長左衛門の「長」'),
 CARD('人の名前が', '炭の名になった'),
 CARD('ただし', 'これも通説にとどまる'),
 tlb(BCH, note='長左衛門の名は代々受け継がれた'),
 tlb(BCH, note='1730年から1854年のおよそ120年間に4人'),
 PH('scholar', text=T('誰が名をつけたのか', '郷土の研究者の意見は分かれる')),
 PH('merchant2', text=T('長左衛門は商人', '窯を焼いた人ではない、という見方も')),
 CARD('技を完成させた人の顔は', '見えてこない'),
 # 03 煙を読む人々 (83-147)
 CH('03', '煙を読む人々', '備長炭の焼き方'),
 CL('kiln_clip2', text=T('備長炭は', 'どのように焼かれるのか')),
 steps(),
 CL('mountain_clip2', text=T('始まりは', '山である')),
 PH('ubame', text=T('ウバメガシ', '海に近い岩山に育つ木')),
 PH('coast1', text=T('炭に使える太さまで', '20年から30年')),
 st(),
 st(cap='そのままでは、窯に並べられない'),
 st(fix=True),
 CL('axe_clip', text=T('1本ずつ', '手で行う仕事')),
 kl('load', cap='次に、木を窯の中へ立てて並べる', sub=''),
 PH('packed', text=T('前の炭を出したばかりの熱い窯へ', '木を立てて並べる（大正12年の図）')),
 kl('load', cap='人が中に入れる熱さではない', sub=''),
 kl('load', cap='長い道具で、外から滑らせて立てかける', sub=''),
 kl('dry'),
 kl('seal'),
 CL('smoke_clip', text=T('ここから何日も', '職人は煙とにらみ合う')),
 kl('seal', cap='煙の色と匂い、立ちのぼる勢い', sub=''),
 kl('seal', cap='見えない窯の中を教える、ただ1つの手がかり', sub=''),
 kl('nerashi', gauge=True),
 kl('nerashi', gauge=True),
 kl('nerashi', gauge=True, cap='600度ほどから、1000度以上へ', sub=''),
 CARD('急げば', '炭が割れてしまう'),
 CARD('慎重になりすぎれば', '締まらない'),
 CL('night_clip', text=T('徹夜になることも', '珍しくない')),
 kl('out'),
 CL('fire_clip', text=T(None, '熱気が顔を焼く')),
 kl('out', cap='窯出しは7時間、ときには12時間', sub=''),
 rg(None, 'キーン、カランコロンと、高い音が山に響く', only='shiro'),
 kl('out', pile=True, cap='灰をかぶせて火を消す', sub='ようやく1つの窯が終わる'),
 PH('sorting', text=T('焼けた炭は', '1本ずつ選り分けられる')),
 CARD('太さ、長さ', '丸いか、割れているか'),
 rs(),
 rs(1),
 rs(0),
 rs(None, '見た目ではわからない傷を、音が知らせる'),
 steps(None, note='木を入れてから、およそ10日'),
 kl('load', cap='窯が冷めないうちに、また次の木を', sub=''),
 yd(),
 yd(),
 steps([0, 1, 2]),
 steps([3, 4, 5]),
 steps(None, note='どの段階でつまずいても、炭は割れるか鈍い音に'),
 CARD('失敗に気づくのは', '10日後に窯を開けたとき'),
 CARD('これだけの手順を', 'たった1人が一代で思いつけるか'),
 PH('lab', text=T('現代の科学は', '窯の中で起きていることを')),
 ce(),
 ce(anim=True, cap='蒸し焼きにすると、水や煙の成分が抜けて縮む'),
 ce(anim=True, cap='温度が上がるほど縮み、炭は硬くなる'),
 ce(p=1, cap='それでも、管の形は消えずに残る'),
 ce(p=1, cap='重さは元の木の10ぶんの1ほど'),
 PH('hooke', text=T('断面に刻まれた', '生きていたころの木の姿')),
 CARD('もう1つ', '目に見えない変化がある'),
 cb(lit=0),
 cb(p=1, lit=1, tag='その証拠に、炭は電気を通すようになる'),
 cb(p=0, lit=0, tag='生の木は、電気をほとんど通さない'),
 tp('none', marks=[[700, '電気を通す'], [1000, 'さらによく通す']], cap='焼く温度が高いほど、電気をよく通す'),
 cb(p=1, lit=1, tag='焼き加減を、電気の流れ方でも測れる'),
 PH('kitchen', text=T('水の匂いを取る', 'ご飯を炊く釜にも')),
 pr(court=True),
 PH('hooke2', text=T('硬く締まった姿の中に', '目に見えない広い空間（1665年の顕微鏡図）')),
 rs(1, 'ひびがなく、固く締まっているほど'),
 PH('sorting2', text=T('叩いて選ぶ習わしは', '理にかなっていた')),
 CARD('何がこの炭を', 'ここまで硬くしたのか'),
 th4('4つの見方'),
 # 04 海辺の硬い木 (148-171)
 CH('04', '海辺の硬い木', '説 1'),
 th4(hi=0),
 PH('coast2', text=T('潮風の吹く', '痩せた岩場に根を張る')),
 ce(cap='栄養の少ない土地で、少しずつ太る', sub='幹の中身がぎっしり詰まる'),
 WK(1, '水に沈むほど', '重い木だともいわれる'),
 ce(anim=True, cap='緻密な木は、焼いて縮んでも緻密'),
 WK(1, '硬い炭は', '硬い木から生まれる'),
 CL('coast_clip', text=T(None, '海を見下ろす急な斜面')),
 CL('woodcut_clip', text=T('祖父が斧を止め', '孫に1本の木を指さして見せる')),
 PH('oak1', text=T(None, '「お前が生まれてからの年月では足りん」')),
 cp('select', cap='「だから、細い幹は残しておくんや」', sub=''),
 PH('trunk', text=T('曲がった幹の', '冷たさと重さ')),
 CL('forest_clip', text=T(None, 'いつかこの木を切るのは、自分かもしれない')),
 cp('select'),
 cp('select', sub='県の資料：およそ300年前からの知恵'),
 cp('select', grow=True, cap='代わりのきかない木だと知っていた', sub=''),
 PH('ubame2', text=T('ウバメガシの名は', '葉の形が馬の目に似ているから？')),
 CARD('炭の等級にも', '「馬目」という呼び名'),
 CARD('木の違いは', '昔から大切な目印'),
 WK(1, 'だが、この説にも', '弱点がある'),
 PH('oak2', text=T('ウバメガシのほかに', 'アラカシなどのカシの木も')),
 WK(1, '和歌山県の試験', 'カシの白炭も、同じくらいよく燃える'),
 CARD('良い木は', '大きな助けになる'),
 CARD('木だけですべてが', '決まるわけではなさそうだ'),
 # 05 ねらしの炎 (172-198)
 CH('05', 'ねらしの炎', '説 2'),
 th4(hi=1),
 kl('nerashi', cap='仕上げのねらしこそが決め手', sub=''),
 kl('seal', cap='蒸し焼きを終えただけの炭', sub='まだ余分な成分が残っている'),
 kl('nerashi', gauge=True, cap='空気を送り込み、温度を一気に押し上げる', sub=''),
 kl('nerashi', gauge=True, cap='残った成分が燃え、さらに縮んで締まる', sub=''),
 CL('smith_clip3', text=T('最後の炎で', '炭を鍛え直す')),
 PH('smith2', text=T('鉄を打つ', '鍛冶の仕事に似ている')),
 BARS('備長炭の中身（紹介されている目安）', [('炭素', 95, 'およそ95パーセント', True), ('そのほか', 5, '', False)], max=150),
 CL('ember_clip3', text=T('混じりけが少ないから', '煙も少なく、炎も上がりにくい')),
 CL('ember_clip', text=T('静かに赤く燃え続ける姿は', '激しい炎をくぐり抜けた炭だから')),
 rg(),
 rg(0, '窯の中で静かに火を消した黒炭'),
 rg(1, '外へかき出した白炭'),
 rg(None, ('仕上げが変われば、別の炭になる', 1)),
 CL('night_clip2', text=T(None, '真夜中の窯の前')),
 kl('nerashi', p=None, cap='小さく開けた口の奥で、赤から黄色へ', sub=''),
 kl('nerashi', cap='石を1つ外しては、炎の色を見る', sub=''),
 kl('nerashi', cap='もう1つ外すまで、また半時を待つ', sub=''),
 CL('dawn_clip', text=T('東の空が白むころ', '炭は向こうが透けるような色に')),
 WK(2, 'だが、この説にも', '弱点がある'),
 CARD('ねらしは', '備長炭だけの技ではない'),
 PH('kiln_other', text=T('白炭は日本の各地で', '空気を送って仕上げるのはどこも同じ')),
 tp('shiro', cap='温度は、高ければよいというものでもない'),
 WK(2, '上げすぎると', '今度は火がつきにくくなる'),
 CARD('なぜ紀州の炭が', '最高級と呼ばれるようになったのか'),
 CARD('火の話だけでは', '答えきれない'),
 # 06 海を渡った窯 (199-224)
 CH('06', '海を渡った窯', '説 3'),
 th4(hi=2),
 MP(EASIA, '大陸から伝わった技？', pins=[PL(CHANGAN, '長安（唐）', -1), PL(KOYA, '紀州', 1, hi=1)], routes=[RT([CHANGAN, [31.2, 121.5], [32.5, 128.5], [33.6, 130.4], [34.2, 133.5], KOYA], None, col='gold', dashed=1)]),
 PH('kukai', text=T('弘法大師', '空海')),
 MP(EASIA, '平安時代の初め（伝承）', pins=[PL(CHANGAN, '長安（唐）', -1), PL(KOYA, '紀伊の山々', 1, hi=1)], routes=[RT([CHANGAN, [31.2, 121.5], [32.5, 128.5], [33.6, 130.4], [34.2, 133.5], KOYA], None, col='gold', dashed=1)], caption='空海が炭焼きの技を持ち帰った？'),
 PH('koyasan', text=T('空海が開いた高野山', 'まさに紀州にある')),
 PH('temple_winter', text=T('山深い寺で冬を越すには', '煙の少ない良い炭が')),
 CARD('窯を造る材料にも', '恵まれていた'),
 kl('nerashi', gauge=True, cap='1000度を超える熱に、何度もさらされる', sub='普通の土や石は崩れてしまう'),
 PH('mountain1', text=T('紀州の山には', '熱に耐える赤土と石')),
 PH('kishu2', text=T('備長炭は', '紀州の風土から生まれる')),
 MP(KISHU, '熊野炭', pins=[PL(KUMANO, '熊野', 1, hi=1), PL(TANABE, '田辺', -1), PL(KOYA, '高野山', 1)], caption='古くからの炭どころ'),
 CL('snow_clip', text=T(None, '雪の舞う山道')),
 PH('carrier', text=T(None, '炭を背負った男が、寺へ')),
 hb('warm', cap='若い僧が、火鉢に1本くべて手をかざす'),
 hb('warm', cap='煙が目にしみない'),
 PH('temple2', text=T(None, '「どうやって焼くのか」')),
 PH('carrier2', text=T(None, '男は笑って首を振った')),
 CARD('「口で言うて', '伝わるもんやない」'),
 CARD('「窯のそばに', '来てもらわんと」'),
 WK(3, 'だが、この説にも', '弱点がある'),
 WK(3, '空海が炭焼きを伝えた話は', 'あくまで伝承'),
 WK(3, '確かめられる記録は', '見つかっていない'),
 PH('kukai2', text=T('名高い僧に結びつける話は', '日本の各地に残る')),
 CARD('窯の土や石が', '炭の質をどこまで左右するのか'),
 tlc(note='平安から江戸まで、長い空白'),
 # 07 江戸が求めた火 (225-252)
 CH('07', '江戸が求めた火', '説 4'),
 th4(hi=3),
 PH('edo', text=T('江戸という大きな町が', 'この炭を育てた')),
 MP(JPV, '紀州藩の専売', pins=[PL(TANABE, '紀州', -1, hi=1), PL(EDO, '江戸', 1)], routes=[RT([TANABE, [33.4, 135.9], [33.9, 137.4], [34.5, 138.6], [35.0, 139.6], EDO], None, col='gold', dashed=1)], caption='炭を江戸へ送り出す'),
 PH('ship', text=T('藩にとっては', '現金を得る頼みの綱')),
 CARD('質が悪ければ', '売れない'),
 CL('craft_clip', text=T('藩は炭焼きを励まし', '腕のよい職人が競い合う')),
 WK(4, '林野庁の資料', '最高の白炭を焼く技が確立された'),
 PH('edo_food', text=T('江戸の町には', '火の良し悪しに厳しい人々')),
 PH('edo_food2', text=T('料理屋は味を競い', '客の舌は肥えていく')),
 CARD('火持ちがよく、煙の少ない炭なら', '多少高くても買う店が'),
 tlb(BGE, note='元禄のころ、日本橋へ送った炭が評判に（伝承）'),
 PH('nihonbashi', text=T(None, '日本橋の河岸')),
 PH('kashi', text=T('船から下ろされた俵', '炭を2本抜き取る')),
 rg(None, '河岸のざわめきの中に、高い音が1つ', only='shiro'),
 PH('nihonbashi2', text=T(None, '周りの男たちが振り返る')),
 CARD('「どこの炭だ」'),
 CARD('「紀州の、備長や」'),
 PH('boat', text=T(None, '船頭が胸を張って答えた')),
 hb('kettle', cap='火鉢の炭と、料理屋の炭'),
 hb('warm', cap='暖を取るだけなら、柔らかい炭で足りる'),
 PH('eel2', text=T('長く安定した火を求める客', '手間のかかる白炭に高い値')),
 CARD('難しい炭を焼き続けるには', '値打ちをわかる人が必要'),
 WK(4, 'だが、この説にも', '弱点がある'),
 WK(4, '評判が広まった理由は', 'よくわかる'),
 WK(4, '売れる前にまず', '鳴るほど硬い炭が焼けていなければ'),
 CARD('欲しがったから生まれたのか', '生まれたから欲しがられたのか'),
 tlb(BGE, BCH, note='完成した年を示す確かな記録は、見つかっていない'),
 # 08 決着はついていない (253-273)
 CH('08', '決着はついていない', '4つの説'),
 th4('どれにも根拠があり、どれも決め手を欠く'),
 th4('岩場で育った緻密な木？', hi=0),
 th4('最後の炎が鍛えた？', hi=1),
 th4('大陸の技と紀州の土？', hi=2),
 th4('江戸の人々の厳しい目？', hi=3),
 fr(),
 fr(1),
 fr(2),
 fr(3),
 fr('all'),
 fr('all', ('紀州の山で重なったとき、炭は鳴り始めた？', 1)),
 CL('smoke_clip2', text=T('炭焼きは', '記録を残しにくい仕事')),
 CL('mountain_clip3', text=T('窯は山の奥', '焼けた炭は使えば消える')),
 PH('ruin', text=T('失敗した炭も、工夫した窯も', 'やがて土に戻る')),
 PH('ceramics', text=T('器や布なら、古い品を比べられる', '火に消える物の歴史は、たどりにくい')),
 hb('warm', cap='役目をきちんと果たしてきた証し'),
 CARD('技を完成させた人の名は', 'どこにも残っていない'),
 CL('smoke_clip', text=T('窯の前で', '煙を読み続けた誰かがいた')),
 CARD('諸説あり', 'まだ解明されていない'),
 CARD('これが今', '誠実に言えることの全て'),
 # 09 山を残して焼く (274-325)
 CH('09', '山を残して焼く', 'いまの備長炭'),
 CL('mountain_clip', text=T('備長炭の技は', '今も和歌山の山で')),
 tlb(B74),
 BARS('和歌山県の白炭の生産量', [('令和5年（2023年）', 927, 'およそ927トン', True)], max=1200),
 kl('seal', cap='窯の仕組みも、煙で中を読む仕事も', sub='江戸のころから大きくは変わらない'),
 CARD('技は山を越えて', '伝わりもした'),
 MP(SHIK, '土佐備長炭', pins=[PL(TANABE, '紀州', 1), PL(MUROTO, '室戸', -1, hi=1)], routes=[RT([TANABE, [33.5, 134.9], MUROTO], None, col='gold', dashed=1)], caption='明治の終わりごろ、四国遍路の職人が'),
 tlb(B14),
 PH('henro', text=T('巡礼の道が', '炭の道にも')),
 CARD('しかし', '行く手は平らではない'),
 CL('city_clip', text=T('電気やガスが広まった昭和30年代', '炭を使う家は急に減った')),
 BARS('紀州備長炭の生産量（目安）', [('2003年ごろ', 100, '100とすると', False), ('約20年後', 50, 'ほぼ半分', True)], max=120),
 PH('oak3', text=T(None, '原木のウバメガシも減っている')),
 cp('select', cap='太い幹だけを選んで切るのは、手間がかかる', sub=''),
 cp('clear', grow=True),
 PH('forest2', text=T('昔の知恵をもう一度', '炭焼き職人に向けた山づくりの研修')),
 CL('craft_clip2', text=T('それでも', '窯に向かう若い人はいる')),
 CL('axe_clip2', text=T('県の外から弟子入りし', '技を学ぶ人も')),
 CARD('ひと通りの仕事を覚えるだけで', '3年から5年'),
 CARD('それでもまだ', '一人前とは呼ばれない'),
 MP(KISHU, '田辺市', pins=[PL(TANABE, '田辺', 1, hi=1)], caption='窯を造る費用を助けるなどして後継ぎを支える'),
 CARD('後継ぎ探しは簡単ではない', '先行きを心配する声は消えていない'),
 cp('select', grow=True, cap='炭を焼くとは、20年後に使う木を山に残すこと', sub=''),
 cp('select', grow=True, cap='今日の炭は、昔の誰かが切らずにおいた幹から', sub=''),
 PH('home_old', text=T(None, 'かつては、どこの家にも炭があった')),
 hb('warm', cap='火鉢の灰に、赤くおこった炭'),
 hb('mochi', cap='鉄瓶が小さく鳴り、餅がゆっくりふくらむ'),
 PH('hibachi_print', text=T('火箸で炭を動かす', '祖母の手つき')),
 hb('warm', cap='冷えた指先をかざすと、じんわりと'),
 CL('ember_clip2', text=T(None, '炎の見えない火は、人を黙らせた')),
 PH('eel3', text=T('今、炭に出会うのは', 'うなぎ屋や焼き鳥屋の店先')),
 CL('ember_clip3', text=T('奥で赤く燃える炭に', '目を向ける人は少ない')),
 PH('restaurant', text=T('ほめられるのは', '料理であり、料理人の腕')),
 CL('forest_clip', text=T('20年以上かけて育った木が', '静かに力を使い切る')),
 CARD('すごいと声高に', '言う必要はないのかもしれない'),
 hb('warm', cap='黙って人を温め、最後は一握りの灰になる'),
 PH('end1', text=T('その潔さに', '昔の人は生き方を重ねた')),
 st(fix=True, cap='山の木を切り、曲がりを直す'),
 kl('nerashi', cap='煙を読み、夜通し炎と向き合う', sub=''),
 rg(None, ('そうして生まれた炭が、キーンと鳴る', 1), only='shiro'),
 PH('end2', text=T('あの澄んだ音は', '受け継がれてきた手仕事の返事')),
 th4('あなたはどの説が真実に近いと思いますか'),
 th4('あなたはどの説が真実に近いと思いますか', hi=0),
 th4('あなたはどの説が真実に近いと思いますか', hi=1),
 th4('あなたはどの説が真実に近いと思いますか', hi=2),
 th4('あなたはどの説が真実に近いと思いますか', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', '火鉢や七輪のある家で育ったかた、炭焼きを見たことのあるかた'),
 rg(None, ('2本をそっと打ち合わせてみてください', 1), only='shiro'),
 PH('end3', text=T('その音の奥に', '煙を読み続けた人々の夜')),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]

# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
EXTRA = {}
XTEXT = {}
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
    S[n - 1] = PH(role, text=T(*XTEXT[n]) if n in XTEXT else T(*ls[:2]) if len(ls) > 1 else T(None, ls[0]))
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
CHK = {24: '01', 60: '02', 83: '03', 148: '04', 172: '05', 199: '06', 225: '07', 253: '08', 274: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'binchotan'}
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
       'title': '紀州備長炭はなぜ鳴るのか', 'title_en': 'Kishu Binchotan: Why Does White Charcoal Ring?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　林野庁・和歌山県の資料ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '炭窯の断面・炭の音・硬さ・温度・木の造り・炭素などの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
