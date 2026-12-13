#!/usr/bin/env python3
"""Scene assignment for 法隆寺の和釘の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; 砂鉄を集める。…締める。 and 和釘の歴史には…明治である。 are joined by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (wakugi is this film's addition: the nail itself, square vs round in wood, forging steps with the heat colour, the furnace,
the nail surface with its oxide film and dissolved oxygen, a hall in section, driving a nail, the sieve of repairs, the Delhi pillar, the Roman nail pit,
the price of wire nails — all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only (Wikimedia Commons, The Met, the Art Institute of Chicago) and GSI aerials; photos are chosen by role (R below).
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('horyuair', 'horyuwide', 'yakushiair', 'sanjoair', 'iseair')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kitagawa Utamaro': '喜多川歌麿', 'Yashima Gakutei': '八島岳亭', 'Eishosai Choki': '栄松斎長喜', "Katsukawa Shun'ei": '勝川春英',
      'James McNeill Whistler': 'ホイッスラー', 'Niwa Tokei': '丹羽桃渓', 'Gyodai': '暁台', 'Utagawa Hiroshige II (Shigenobu)': '二代歌川広重', 'Suzuki Harunobu': '鈴木春信',
      'Claude-Siméon Passemant': 'パスマン', 'Studio of Kano Takanobu': '狩野孝信の工房', 'Raimund von Stillfried': 'シュティルフリート'}
PHOTO = {}
for l in open('SOURCES.jsonl', encoding='utf-8'):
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
def CB(key, a=.34): return {'clip': key, 'a': a}   # a film clip faintly behind a card
def CLIP(key, start=0, **kw): return {'layout': 'clip', 'clip': key, 'start': start, **kw}   # a public-domain / CC0 film clip (assets/clips/<key>/)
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
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def WEAK(n, name): return CARD('だが、', 'この説にも弱点がある。', kicker=f'説 {n} · {name}')

LX = 1360   # label column right of the drawings
LX = 1360   # label column right of the drawings
def WK(mode, kicker=None, **kw): return {'layout': 'wakugi', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def lbs(*a, x=LX, y=420, s=40, gap=64):
    """label column: strings, or (text, hi) pairs"""
    out = []
    for i, v in enumerate(a):
        t, h = (v, 0) if isinstance(v, str) else v
        out.append(LB(t, x, y + i * gap, s=s, hi=h))
    return out
def _L(l, kw, x=LX, y=420, s=40):
    if 'labels' in kw: return kw.pop('labels')
    return lbs(*l, x=kw.pop('lx', x), y=kw.pop('ly', y), s=s)
def nail(*l, k='和釘（模式図）', **kw): return WK('nail', k, labels=_L(l, kw, 330, 820), **kw)
def grip(*l, k='木の中の釘（断面の模式図）', **kw): return WK('grip', k, labels=_L(l, kw), **kw)
def forge(*l, k='鍛冶の仕事（模式図）', **kw): return WK('forge', k, labels=_L(l, kw, 1180, 360), **kw)
def tatara(*l, k='砂鉄から鉄へ（模式図）', **kw): return WK('tatara', k, labels=_L(l, kw, 1180, 420), **kw)
def film(*l, k='釘の表面（拡大の模式図）', **kw): return WK('film', k, labels=_L(l, kw, 1230, 420, 36), **kw)
def ox10(*l, k='説2 · 鉄の中の酸素', **kw): return WK('ox10', k, labels=_L(l, kw, 1380, 420), **kw)
def wood(*l, k='お堂の断面（模式図）', **kw): return WK('wood', k, labels=_L(l, kw, 1375, 480, 32), **kw)
def drive(*l, k='釘を打つ（模式図）', **kw): return WK('drive', k, labels=_L(l, kw, 360, 830, 38), **kw)
def sieve(*l, k='説4 · 修理のたびのふるい（模式図）', **kw): return WK('sieve', k, labels=_L(l, kw, 1330, 420, 38), **kw)
def pillar(*l, k='デリーの鉄柱（模式図）', **kw): return WK('pillar', k, labels=_L(l, kw, 900, 440), **kw)
def hoard(*l, k='ローマ軍の釘の穴（模式図）', **kw): return WK('hoard', k, labels=_L(l, kw, 1300, 760, 34), **kw)
def price(n=3, **kw): return WK('price', '洋釘の値段', n=n, **kw)
STEPS = [{'label': '砂鉄と\n炭', 'col': '#2F2D2B'}, {'label': '炉で\n鉄に', 'col': '#C8381E'}, {'label': '叩いて\n整える', 'col': '#E08A3A'}, {'label': '延ばして\n形に', 'col': '#F0C060'}, {'label': '叩き\n締め', 'col': '#8FD0E8'}]
def steps(hi=None, **kw): return AZ('chain', '和釘ができるまで', steps=STEPS, hi=hi, dt=.25, **kw)
OVL = [{'label': '木炭の\n鉄', 'col': '#4B4946'}, {'label': '槌で\n締めた肌', 'col': '#8FD0E8'}, {'label': '抱く\n木', 'col': '#C79A62'}, {'label': '直す\n人の手', 'col': '#C9A46A'}]
def ovl(hi=None, **kw): return AZ('chain', '重なりとして見ると', steps=OVL, hi=hi, dt=.3, **kw)
LIFE = [{'label': '若い頃\n手伝う', 'col': '#8FD0E8'}, {'label': '働き盛り\n中心に', 'col': '#C9A46A'}, {'label': '年を重ね\n教える', 'col': '#E08A3A'}]
def life(hi=None, **kw): return AZ('chain', '20年に1度の仕事', steps=LIFE, hi=hi, dt=.3, **kw)
TH4 = [{'k': '説 1', 'name': '混じりけの\n少ない鉄'}, {'k': '説 2', 'name': '目に\n見えない膜'}, {'k': '説 3', 'name': 'ヒノキの\n懐'}, {'k': '説 4', 'name': '残った釘\nだけを見る'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E607 = ev(607, '完成と伝わる', '聖徳太子ゆかり', 1); E670 = ev(670, '火災で焼け落ちる', '日本書紀', -1); E667 = ev(667, '金堂の天井板の木', '667・668年に伐採', 1)
E673 = ev(673, '五重塔の木', '673年ごろ', -1); E710 = ev(710, '建て直しが進む', '遅くとも8世紀初め', 1)
def htl(evs, **kw): return TL('法隆寺の年表', [580, 740], 20, list(evs), **kw)
N710 = ev(710, '奈良に都', '平城京', 1); N712 = ev(712, '古事記', '', -1); N720 = ev(720, '日本書紀', '', 1); N1008 = ev(1008, '源氏物語', 'このころ', -1)
def ntl(evs, **kw): return TL('1300年前といえば', [650, 1050], 50, list(evs), **kw)
R62 = ev(1962, '古い釘28点', '成分・顕微鏡', 1); R05 = ev(2005, '表面の膜', '備中国分寺の釘', -1); R14 = ev(2014, '鉄の中の酸素', '西大寺などの釘', 1)
def rtl(evs, **kw): return TL('和釘の研究', [1950, 2025], 10, list(evs), **kw)
HORYU = [34.6143, 135.7344]; YAKUSHI = [34.6683, 135.7845]; SANJO = [37.6367, 138.9617]; ISE = [34.4550, 136.7256]
BG_HO = B('horyuair', None, 2400, .38)
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}   # a photograph chosen by role (R below)
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}             # a film clip chosen by role
S = [
 # はじめに (1-18)
 PH('rust', text=T('鉄は', '必ず錆びる')),
 nail(('1300年前の鉄の釘が', 1), 'なぜ朽ちずに残ったのか', glow=1),
 film(k='雨に当たった鉄（拡大の模式図）', rust=1),
 film('数日で赤くなり', ('何年かで指で折れるほどに', 1), k='雨に当たった鉄（拡大の模式図）', rust=1),
 CARD('鉄とは本来', 'そういうものである。'),
 P('horyuair', HORYU + [0], (2600, 1500), rings=[PL(HORYU, '法隆寺', 1, r=60)], text=T('ところが奈良の法隆寺から', '古い釘が形をとどめて見つかる')),
 PH('kondo', text=T('法隆寺 金堂', '世界最古の木造建造物（文化庁）')),
 PH('pagoda', text=T(number='1993', unit='年', caption='日本で最初の世界遺産の1つに')),
 PH('eaves', text=T('柱や梁の陰で', '木と木をつなぎ続けてきたもの')),
 nail(('手で打たれた鉄の釘', 0), ('和釘', 1)),
 CARD('昔の鉄なのだから、', '今の鉄より質が悪いはず？'),
 CARD('そう考えるのが', '自然だろう。'),
 CL('smith2', text=T('工場も温度計もない時代', '炭の火と槌だけで作られた鉄')),
 CARD('だが、現代の分析装置で', 'のぞいてみると……', gold=1),
 PH('horyuold', text=T('法隆寺の釘を手がかりに', '古代の鍛冶が鉄に残したものの謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 角のある釘 (19-45)
 CH('01', '角のある釘', '和釘とは何か', BG_HO),
 nail(),
 nail('日本で昔から作られてきた', ('手打ちの釘', 1)),
 nail(compare=1, k='今の釘と和釘（模式図）', labels=[LB('針金を機械で切って作る', 300, 880, s=34)]),
 nail(compare=1, xsec=1, k='今の釘と和釘（模式図）', labels=[LB('胴は丸く、太さはどこも同じ', 300, 880, s=34)]),
 CL('smith', text=T('和釘は', '熱した鉄を槌で叩いて延ばす')),
 nail(compare=1, xsec=1, k='今の釘と和釘（模式図）', labels=[LB('断面は四角、先へ向かって細く', 300, 880, s=34, hi=1)]),
 PH('oldnails', text=T('大きさも形も', 'さまざまだった')),
 nail(ruler=1, k='お堂の太い木を留める釘（模式図）'),
 nail(heads=1, k='頭の形（模式図）'),
 PH('smithprint', text=T('使う場所に合わせて', '鍛冶が1本ずつ打ち分けた')),
 grip(),
 grip(),
 grip(),
 nail(('表面に残る槌の跡', 1), '木とのなじみを助けたとされる', anim=False, k='槌の跡（模式図）'),
 PH('corridor', text=T('何度も直しながら使う建物', '釘は抜くことも考えて選ばれた')),
 drive(('木を傷めずに抜き、', 0), ('替えて、また打ち直す', 1), hit=1),
 PH('kondo2', text=T('古い建物が長く生きた陰に', '手入れの積み重ね')),
 CARD('釘もまた、', 'その手入れの輪の中にあった。'),
 CARD('もっとも、釘は', 'どこまでも脇役である。'),
 PH('roof', text=T('人が見上げるのは', '柱の太さや屋根の反り')),
 PH('roof', text=T('釘に目をとめる人は', 'ほとんどいない')),
 drive(('人の目の届かない場所で', 0), ('働き始める', 1), hit=1),
 wood(('釘が朽ちれば', 0), ('建物はゆるむ', 1), rain=False),
 wood('屋根を支える木', '床板', ('扉の金具', 1), rain=False),
 CARD('見えないところで', '何百年も働く。'),
 nail('見えない場所で働く鉄', ('それが和釘', 1), glow=1),
 # 02 飛鳥からの時間 (46-74)
 CH('02', '飛鳥からの時間', '1300年を超える釘', B('pagoda', None, 1500, .4)),
 P('horyuair', HORYU + [0], (1800, 1200), rings=[PL(HORYU, '法隆寺', 1, r=60)], text=T('法隆寺の釘は', 'どれほど古いのか')),
 CARD('実は、ここから少し', '込み入った話になる。'),
 htl([hi_(E607)]),
 htl([E607, hi_(E670)]),
 PH('pagoda2', text=T('今の金堂や五重塔は', 'その後に建て直されたもの')),
 htl([E607, E670, hi_(E710)]),
 PH('wood', text=T('木の年輪を', '調べた研究')),
 htl([E607, hi_(E667), E670, E710]),
 htl([E607, E667, E670, hi_(E673), E710]),
 CARD('細かな順番には', '今も議論が残る。'),
 PH('kondo', text=T(number='1300', unit='年以上', caption='流れた時間は動かない')),
 ntl([hi_(N710)]),
 ntl([N710, hi_(N712), hi_(N720)]),
 ntl([N710, N712, N720, hi_(N1008)]),
 PH('kondo2', text=T('地震にも台風にも', '耐えてきた木の中に')),
 CARD('世界に目を向けると、', '古い鉄が残った例はほかにもある。'),
 PH('delhi', text=T('インド・デリーの鉄の柱', 'およそ1600年前')),
 pillar(('重さは6トン超', 1)),
 pillar('屋根もない場所で', ('雨を浴びても崩れない', 1)),
 pillar('鉄に多いリンが', ('表面に薄い膜', 1)),
 hoard(k='スコットランド · ローマ軍の砦の跡（1960年ごろ）', labels=[LB('87万本を超える釘', 300, 300, s=46, hi=1)]),
 hoard(k='スコットランド · ローマ軍の砦の跡（1960年ごろ）', labels=[LB('深い穴にまとめて埋められた', 300, 300, s=40)]),
 hoard(k='スコットランド · ローマ軍の砦の跡（1960年ごろ）', labels=[LB('外側は錆びて固まり', 300, 300, s=40)]),
 hoard(k='スコットランド · ローマ軍の砦の跡（1960年ごろ）', labels=[LB('殻に守られた内側', 300, 300, s=40, hi=1)]),
 ROWS('古い鉄が残った理由', [('デリーの柱', '膜'), ('ローマの釘', '錆の殻'), ('法隆寺の釘', '？')]),
 ROWS('古い鉄が残った理由', [('デリーの柱', '膜', 1), ('ローマの釘', '錆の殻'), ('法隆寺の釘', '？')]),
 ROWS('古い鉄が残った理由', [('デリーの柱', '膜'), ('ローマの釘', '錆の殻', 1), ('法隆寺の釘', '？')]),
 ROWS('古い鉄が残った理由', [('デリーの柱', '膜'), ('ローマの釘', '錆の殻'), ('法隆寺の釘', '？', 1)]),
 # 03 炎と槌の仕事 (75-131)
 CH('03', '炎と槌の仕事', '和釘ができるまで', {'clip': 'X_forge', 'a': .4}),
 steps(),
 CL('smith', text=T('始まりは', '鉄を取り出す仕事')),
 tatara(('砂鉄と炭を', 0), ('炉で熱する', 1), feed=1),
 tatara('砂鉄を集め、炭を焼き', ('何日も風を送る', 1), feed=1, wind=1),
 tatara('火が弱ければ生まれず', ('強すぎれば扱いにくい', 1), wind=1),
 PH('tataraart', text=T('炭を焼く人、砂鉄を運ぶ人', '火を見る人がいた')),
 tatara(k='取り出した鉄（模式図）', bloom=1, labels=[LB('そのままでは', 1180, 420), LB('釘にならない', 1180, 484, hi=1)]),
 tatara(k='取り出した鉄（模式図）', bloom=1, labels=[LB('鉄滓（てっさい）', 1180, 420, hi=1), LB('不純な物が混じる', 1180, 484, s=34)]),
 tatara(k='取り出した鉄（模式図）', bloom=1, labels=[LB('炭素の量も', 1180, 420), LB('まちまち', 1180, 484, hi=1)]),
 forge(('熱しては叩き', 0), ('また熱しては叩く', 1), shape='lump', heat=.7, strike=1),
 forge('叩くたびに火花', ('余分なものが飛び出す', 1), shape='lump', heat=.75, strike=1, sparks=1, slag=1),
 forge(('細長く延ばす', 1), shape='bar', heat=.7, strike=1),
 P('yakushiair', YAKUSHI + [0], (1500, 1100), rings=[PL(YAKUSHI, '薬師寺', 1, r=50)], text=T('薬師寺の西塔の再建', '松山の鍛冶屋が古代の釘を')),
 PH('yakushi', text=T(number='7000', unit='本', caption='1981年 · 古代の形の釘をよみがえらせた')),
 CL('smith2', text=T('仕事場を訪ねた記事に', '作り方が詳しく残る')),
 forge(shape='bar', heat=.92, temp='約1000度'),
 forge(shape='bar', anim=1, **{'from': 0}, heat=1, scale=1),
 forge(('四角く延ばす', 1), shape='square', heat=.7, strike=1),
 forge('頭になる部分を残し', ('穴の開いた台で太さを確かめる', 1), shape='square', heat=.55, die=1),
 forge('頭をつぶして広げ', ('先を尖らせる', 1), shape='point', heat=.7, strike=1),
 CARD('ここで', '終わりではない。'),
 forge('余熱の残るうちに', ('全体をもう一度叩く', 1), shape='nail', heat=.4, strike=1),
 forge(('叩き締め', 1), shape='nail', heat=.4, strike=1),
 forge(('槌に水をつけて打つ', 1), shape='nail', heat=.5, strike=1, wet=1, steam=1),
 CL('forge', text=T('水が一瞬で湯気になり', 'もろい皮が吹き飛ぶ')),
 CL('forge', text=T('1000年もたせるには', 'この何秒かの仕事が大切')),
 CARD('記事を書いた学生も、', '釘を打たせてもらった。'),
 CARD('だが先がつぶれて、', 'さじのような形に。'),
 forge(('熱いうちは軟らかい', 1), shape='point', heat=.8),
 forge(('冷めれば硬くなる', 1), shape='point', anim=1, **{'from': .8}, heat=.05),
 CARD('迷っている時間は', 'ないのである。', gold=1),
 steps(),
 steps(labels=[LB('どこか1つでも手を抜けば', 300, 860, s=36), LB('釘は早く傷む', 300, 920, s=36, hi=1)]),
 PH('horyuold2', text=T('出来ばえがわかるのは', '何百年も先')),
 CL('forge2', text=T('確かめられない仕事を', 'どうやって磨いたのか')),
 CARD('和釘の謎には、', '鉄の研究者たちも引きつけられた。'),
 rtl([hi_(R62)]),
 ROWS('1962年の論文で調べた釘（一部）', [('法隆寺', '金堂'), ('平等院', '鳳凰堂（宇治）'), ('醍醐寺', '五重塔（京都）')]),
 CARD('釘を切り、成分をはかり、', '断面を顕微鏡でのぞいた。'),
 rtl([R62, hi_(R05)]),
 film(('酸化物の膜', 1), '細かな結晶が詰まる', k='2005年 · 備中国分寺の釘（拡大の模式図）', film=1),
 film(k='2005年 · 備中国分寺の釘（拡大の模式図）', film=1, thick='厚さ約1000分の4ミリ'),
 rtl([R62, R05, hi_(R14)]),
 CARD('西大寺の釘は', '1300年ごろのものとされる。'),
 film(('鉄の中の酸素まで', 1), '電子の線を当てて調べた', k='2014年の研究（模式図）', oxy=1),
 rtl([R62, R05, R14]),
 rtl([hi_(R62), R05, R14], labels=[LB('成分 → 混じりけの少なさ', 300, 880, s=34)]),
 rtl([R62, hi_(R05), R14], labels=[LB('顕微鏡 → 薄い膜', 300, 880, s=34)]),
 rtl([R62, R05, hi_(R14)], labels=[LB('さらに細かく → 隠れた酸素', 300, 880, s=34)]),
 CARD('50年を超えて、', '釘の外側と内側を行き来してきた。'),
 CARD('しかも', '調べられる釘の数は限られている。'),
 PH('repair', text=T('修理で役目を終えた釘だけが', '研究者の手元に届く')),
 PH('carpenter', text=T('建物を直す人たちの仕事と', 'ともに進んだ研究')),
 nail('1本の釘に', ('多くの目が注がれてきた', 1), glow=1),
 CARD('それでも、答えは', '1つにまとまっていない。'),
 th4(),
 # 04 混じりけの少ない鉄 (132-157)
 CH('04', '混じりけの少ない鉄', '説 1', {'clip': 'X_smith', 'a': .4}),
 th4(hi=0),
 ROWS('1962年の論文 · 古い釘に含まれるもの', [('マンガン', 'ごくわずか'), ('硫黄', 'ごくわずか'), ('銅', 'ごくわずか')]),
 tatara(('多くは砂鉄から', 1), '作られた鉄と推定', feed=1),
 film(('硫黄', 1), '鉄を錆びやすく、もろくする', k='説1 · 硫黄という厄介者（模式図）', rust=1),
 CARD('硫黄が少なければ、', '錆の広がる足がかりも少ない。'),
 ROWS('説1 · 燃料と硫黄', [('今の製鉄', 'コークス（石炭から）', 1), ('昔の製鉄', '木炭')]),
 ROWS('説1 · 燃料と硫黄', [('今の製鉄', 'コークス · 硫黄を取り除く工夫', 1), ('昔の製鉄', '木炭')]),
 ROWS('説1 · 燃料と硫黄', [('今の製鉄', 'コークス · 硫黄を取り除く工夫'), ('昔の製鉄', '木炭', 1)]),
 ROWS('説1 · 燃料と硫黄', [('今の製鉄', 'コークス · 硫黄を取り除く工夫'), ('昔の製鉄', '木炭 · 硫黄がほとんどない', 1)]),
 CARD('古い作り方だったからこそ、', '混じりけの少ない鉄が生まれた？'),
 CL('smith', text=T('純度の高い鉄を手に入れることが', '何より大事（松山の鍛冶屋）')),
 PH('river', text=T('川べりの風景を', '思い浮かべてみたい')),
 PH('river', text=T('水の底にたまった', '黒い砂をすくう')),
 tatara(k='砂鉄を選ぶ（模式図）', feed=1, labels=[LB('軽い砂は流れ', 1180, 420), LB('重い粒だけが残る', 1180, 484, hi=1)]),
 PH('river', text=T('どの川の砂が', 'よい鉄になるのか')),
 PH('river', text=T('見分けは', '手の感触から覚えたのかもしれない')),
 PH('smithphoto', text=T('売られている鉄で', '間に合わせようとはしなかった')),
 PH('smithphoto', text=T('昔の釘に近い鉄を', '探すところから')),
 CARD('形をまねるだけでは、', '長い時間に耐える釘にはならない。'),
 WEAK(1, '混じりけの少ない鉄'),
 tatara(k='説1の弱点（模式図）', bloom=1, labels=[LB('古い釘に', 1180, 420), LB('鉄滓がとても多い', 1180, 484, hi=1)]),
 tatara(k='説1の弱点（模式図）', bloom=1, labels=[LB('炭素の量に', 1180, 420), LB('大きなむら', 1180, 484, hi=1)]),
 CARD('隅々まで清らかな鉄だった', 'わけではない。'),
 CARD('少数ながら、', '鉄鉱石から作られたらしい釘も。'),
 CARD('材料の良さだけでは、', '説明が足りない。', gold=1),
 # 05 目に見えない膜 (158-181)
 CH('05', '目に見えない膜', '説 2', B('tetsubin', None, 1500, .4)),
 th4(hi=1),
 film(('赤い錆：鉄をむしばむ', 0), ('黒い錆：鉄を守る', 1), k='説2 · 2つの錆（模式図）', rust=1),
 PH('tetsubin', text=T('南部鉄瓶の内側や', '鉄のフライパンの黒さ')),
 film(('黒い錆の膜がぴたりと張りつくと', 1), '水や空気が届きにくい', k='説2 · 黒い錆の膜（模式図）', film=1),
 rtl([R62, R05, hi_(R14)], labels=[LB('膜はなぜできるのか', 300, 880, s=36, hi=1)]),
 ox10(),
 CARD('普通に考えれば、', '酸素は錆のもとである。'),
 film(('余分な酸素のおかげで', 0), ('すばやく緻密な膜ができる', 1), k='説2 · 研究者の考え（模式図）', oxy=1, film=1),
 film(('錆のもとが', 0), ('錆を止める盾になる', 1), k='説2 · 研究者の考え（模式図）', oxy=1, film=1),
 film(('今の製鉄', 0), ('酸素は丁寧に取り除かれる', 1), k='今の鉄（模式図）', oxy='few'),
 film(('昔の鍛冶は', 0), ('取り除く方法を持たなかった', 1), k='昔の鉄（模式図）', oxy=1),
 CARD('その足りなさが、', '思いがけず鉄を長もちさせた。'),
 CL('forge2', text=T('夜明け前の', '鍛冶場を思い描く')),
 forge('槌に水を含ませ', ('赤い釘に振り下ろす', 1), shape='nail', heat=.6, strike=1, wet=1, steam=1),
 forge('白い湯気が上がり', ('黒い皮が散らばる', 1), shape='nail', heat=.55, strike=1, wet=1, steam=1, slag=1),
 nail(('青みを帯びた黒い肌', 1), anim=False, k='打ち上がった釘（模式図）', glow=1),
 PH('smithphoto2', text=T('この色になるまで打て', '師匠は釘を灯りにかざす')),
 PH('smithphoto2', text=T('理屈は知らなくても', 'よい肌の色は目が覚えていた')),
 WEAK(2, '目に見えない膜'),
 ROWS('説2の弱点 · 2014年に詳しく調べた釘', [('鎌倉時代の釘', ''), ('江戸時代の釘', '')]),
 ROWS('説2の弱点 · 2014年に詳しく調べた釘', [('鎌倉時代の釘', ''), ('江戸時代の釘', ''), ('法隆寺の古い釘', 'そのものではない', 1)]),
 ox10('論文の表の値は', ('ほかの和釘より', 0), ('ずっと低い', 1), horyu=1.6, k='説2の弱点 · 鉄の中の酸素（模式図）'),
 CARD('飛鳥の釘にも同じ仕組みが当てはまるとは、', 'まだ言い切れない。'),
 # 06 ヒノキの懐 (182-215)
 CH('06', 'ヒノキの懐', '説 3', B('forest', None, 1500, .4)),
 th4(hi=2),
 PH('forest', text=T('釘を守ったのは', 'ヒノキと乾いた空気？')),
 film(('水と酸素の', 0), ('両方がそろうと錆びる', 1), k='説3 · 錆びる条件（模式図）'),
 CARD('どちらかを断てば、', '錆はなかなか進まない。'),
 PH('kondo2', text=T('法隆寺の西の伽藍', 'ヒノキを惜しみなく使う')),
 drive(('締まった木の繊維に', 0), ('ぴったりと抱かれる', 1), k='説3 · 木の中の釘（模式図）'),
 drive(('空気が入り込む隙間は', 0), ('ごくわずか', 1), k='説3 · 木の中の釘（模式図）'),
 wood(('軒が深い', 1)),
 wood('雨は柱や壁に', ('直接かかりにくい', 1)),
 wood('石を積んだ高い土台', ('地面の湿り気から遠い', 1)),
 wood('木を湿らせない工夫は', ('鉄を湿らせない工夫', 1)),
 CL('rain', text=T('雨ざらしの釘は数年でもろく', 'お堂の中の釘は残る')),
 CARD('この違いを考えれば、', 'うなずける話である。'),
 PH('hinoki', text=T('木のほうにも', '長い時間を支える力')),
 PH('hinoki', text=T('ヒノキは伐られてからも', '強さを長く保つ')),
 PH('carpenter2', text=T('山のどちら側に生えた木か', 'まで見て使い所を決めた')),
 drive('木が痩せず、ゆるまず', ('釘も同じ場所にとどまる', 1), k='説3 · 木の中の釘（模式図）'),
 CARD('釘が木を支え、', '木が釘を支える。', gold=1),
 CARD('そんな間柄だったのかも', 'しれない。'),
 PH('carpenter', text=T('普請の場面を', '想像してみたい')),
 drive(('足場の上で', 0), ('太い木に細い穴を開ける', 1), k='普請（模式図）'),
 drive(('いきなり打てば', 0), ('木が割れる', 1), k='普請（模式図）'),
 drive(('穴は釘より', 0), ('少しだけ狭く', 1), k='普請（模式図）'),
 drive(('槌で打ち込むと', 0), ('きしみながら沈んでいく', 1), hit=1, k='普請（模式図）'),
 drive(('音が高く澄んだら', 0), ('しっかり入ったしるし', 1), ring=1, k='普請（模式図）'),
 PH('carpenter2', text=T('若い大工は', 'その音を体で覚える')),
 WEAK(3, 'ヒノキの懐'),
 PH('temple', text=T('よい木と屋根に守られた釘は', '日本中にあったはず')),
 CARD('それでも多くの建物で、', '釘は傷んで取り替えられた。'),
 wood(('木の中は', 0), ('いつも乾いているとは限らない', 1), damp=1, rain=False, k='説3の弱点（模式図）'),
 wood(('湿気がこもれば', 0), ('かえって錆が進む', 1), damp=1, rain=False, k='説3の弱点（模式図）'),
 CARD('木が守ったとしても、', 'それだけで1300年に届くのか。'),
 CARD('そこはまだ', '確かめられていない。'),
 # 07 残った釘だけを見ている (216-239)
 CH('07', '残った釘だけを見ている', '説 4', B('kondo', None, 1500, .4)),
 th4(hi=3),
 sieve(('たまたま残った', 0), ('良い釘だけを見ている？', 1), passes=4, end=1),
 PH('kondo2', text=T('法隆寺は', '何度も修理を受けてきた')),
 PH('pagoda', text=T(kicker='昭和の大修理', number='半世紀', caption='1934年から1985年まで')),
 sieve('修理のたびに', ('朽ちた釘は替えられた', 1), passes=4, anim=1, fresh=1),
 sieve('ふるいにかけられた末に', ('丈夫な釘だけが残った', 1), passes=4, end=1),
 CARD('だとすれば、飛鳥の釘が', 'みな優れていたとは言えない。'),
 tatara(k='説4 · 1962年の論文が指摘したむら（模式図）', bloom=1, labels=[LB('硬さも成分も', 1180, 420), LB('ばらばら', 1180, 484, hi=1)]),
 sieve('長もちする釘もあれば', ('早く傷む釘もあった', 1), passes=2),
 PH('repair', text=T('修理の現場を', '思い浮かべてみよう')),
 PH('oldnails', text=T('布の上に', '抜き取った釘が並ぶ')),
 PH('oldnails', text=T('触れただけで崩れる釘', '澄んだ音を立てる釘')),
 PH('oldnails', text=T('棟梁はその1本を', '黙って眺める')),
 CARD('まだ使えるか、', 'もう休ませるか。'),
 sieve('その判断が', ('何百年もくり返された', 1), passes=3, fresh=1),
 sieve('地震や台風で', ('弱い釘は曲がり、折れる', 1), passes=4, fresh=1),
 sieve('建物の中で', ('選び直しが進んだ', 1), passes=4, end=1),
 CARD('長い年月そのものが、', '厳しい検査役だった。'),
 CARD('だが、', 'この説にも答えられないことがある。', kicker='説 4 · 残った釘だけを見ている'),
 nail('1000年を超えて残る鉄が', ('確かに作られていた', 1), glow=1),
 CARD('その事実は', '変わらない。'),
 CARD('なぜその釘は', '残ることができたのか。', gold=1),
 PH('horyuold', text=T('問いは', 'また初めの場所へ')),
 # 08 決着はついていない (240-259)
 CH('08', '決着はついていない', '4つの説を並べて', B('horyuold', None, 1500, .4)),
 th4(),
 th4(hi=0), th4(hi=1), th4(hi=2), th4(hi=3),
 CARD('おそらく、これらは', '打ち消し合うものではない。'),
 ovl(),
 ovl(hi=3),
 ovl(),
 PH('horyuold2', text=T('飛鳥の鍛冶の考えは', '書き残されていない')),
 CARD('1000年もたせるつもりで', '打ったのか。'),
 CARD('それとも、目の前の仕事を', '丁寧にこなしただけだったのか。'),
 nail(('釘は何も語らない', 1), anim=False),
 CARD('調べるには', '難しさもある。'),
 nail(compare=1, xsec=1, k='断面を見るには（模式図）', labels=[LB('中身を知るには、切って断面を見る', 300, 880, s=34)]),
 CARD('飛鳥の釘は、', 'むやみに切ってよいものではない。'),
 CARD('知りたいという気持ちと、', '残したいという願い。'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、誠実に言えることの', '全てである。'),
 # 09 三条に残る火 (260-306)
 CH('09', '三条に残る火', '和釘を打つ町', B('sanjoair', None, 2400, .4)),
 CARD('和釘の歴史には大きな曲がり角があった。', '明治である。'),
 PH('wirenail', text=T('1872年ごろから', '海外の釘が日本へ')),
 nail(compare=1, k='機械で作られた丸い釘 · 洋釘（模式図）'),
 price(n=2),
 price(n=3),
 CARD('これでは', '勝負にならない。'),
 PH('smithmeiji', text=T('1本ずつ槌で打つ和釘は', '暮らしから急速に姿を消した')),
 PH('smithmeiji', text=T('町の鍛冶屋にとって', '釘は毎日の暮らしを支える品')),
 CARD('その注文が、20年ほどの間に', '目に見えて減っていく。'),
 PH('tools', text=T('包丁や農具に仕事を移す者', '槌を置いた者')),
 CARD('長く受け継がれてきた手の記憶は、', 'このとき途絶えかけた。'),
 CL('forge', text=T('それでも', '火は消えなかった')),
 P('sanjoair', SANJO + [0], (5000, 3400), rings=[PL(SANJO, '新潟県三条市', 1, r=70)], text=T('金物の町', '新潟県三条市')),
 P('sanjoair', SANJO + [0], (3400, 2600), text=T(number='1650', unit='年ごろ', caption='から釘を大量に作ってきたとされる')),
 PH('edofire', text=T('火事や災害で失われた家を建て直す', '釘はいくらあっても足りない')),
 PH('riverboat', text=T('川の舟で運ばれ', '江戸をはじめ各地へ')),
 PH('tools', text=T('鎌やはさみ、大工道具へ', '仕事は広がった')),
 CL('smith', text=T('その町に、今も', '和釘を打つ人たちがいる')),
 P('iseair', ISE + [0], (2600, 1800), text=T(number='28万', unit='点', caption='2013年の伊勢神宮の式年遷宮に納めた和釘と金物')),
 PH('ise', text=T('式年遷宮', '20年に1度、社殿を新しく造り替える')),
 P('sanjoair', SANJO + [0], (4200, 3000), text=T('和釘のような建築金物の技', '全国でも三条のほかにわずか')),
 CARD('20年に1度という間隔は、', '技を伝えるための長さともいわれる。'),
 life(),
 life(labels=[LB('1人の職人が、生涯に何度か同じ仕事に出会う', 300, 880, s=34)]),
 P('sanjoair', SANJO + [0], (3000, 2400), text=T(number='800', unit='人以上', caption='三条の鍛冶道場で和釘作りを体験する小学生（毎年）')),
 CL('smith2', text=T('赤く焼けた鉄を台に載せ', '重い槌を振り下ろす')),
 forge('曲がってばかりの釘が', ('やがて角のある形に', 1), shape='nail', heat=.6, strike=1),
 CL('smith', text=T('火の色を見て', '冷める前に叩く')),
 CL('smith2', text=T('その手順は', '飛鳥の鍛冶とそれほど変わらない')),
 CARD('考えてみれば、', '私たちの家の中にも釘はある。'),
 PH('tansu', text=T('壁の裏、床の下', '古い箪笥の背にも')),
 CARD('ふだん', '気にかけることはない。'),
 nail('気にかけずにいられるのは', ('釘がきちんと働いているから', 1), anim=False),
 PH('oldnails2', text=T('抜いた釘を', '捨てずに取っておく')),
 PH('oldnails2', text=T('叩いて曲がりを直し', '空き缶にためておく')),
 CARD('そんな祖父や父の姿を', '覚えているかたもいるだろう。'),
 CARD('釘1本を惜しむ暮らしは、', 'それほど昔のことではない。'),
 PH('pagoda2', text=T('法隆寺の釘を打った人の名は', 'どこにも残っていない')),
 PH('pagoda2', text=T('木の中に隠れる仕事', '褒められることも少なかった')),
 CARD('それでも', '手を抜かなかった。'),
 CARD('誰かに見せるため', 'ではない。'),
 CL('forge2', text=T('建物が長く立ち続けることを願い', '火の前に座り、槌を振った')),
 nail('その証が、1300年の後に', ('木の中から現れた', 1), glow=1),
 CARD('すごいと声高に言う必要は', 'ないのかもしれない。'),
 nail(('黒い1本の釘を前に', 0), ('ただ静かに手を合わせたくなる', 1), anim=False, glow=1),
 CARD('それで十分なのだと', '思う。', gold=1),
 # おわりに (307-317)
 th4('あなたはどの説が真実に近いと思いますか'),
 th4('あなたはどの説が真実に近いと思いますか', hi=0), th4('あなたはどの説が真実に近いと思いますか', hi=1),
 th4('あなたはどの説が真実に近いと思いますか', hi=2), th4('あなたはどの説が真実に近いと思いますか', hi=3),
 COMMENT('コメント欄でお聞かせください', 'あなたのお考えを'),
 COMMENT('お話を楽しみにお待ちしています', '大工仕事の経験、古い釘の思い出'),
 PH('eaves', text=T('古い寺を訪ねたら', '柱の陰に目を向けてみてください')),
 nail('名も知らぬ鍛冶が打った小さな鉄が', ('今も黙って木を支えている', 1), glow=1),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('kondo', text=T('それではまた', '次の謎でお会いしましょう')),
]

# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {'rust': 'met_iron_nails_european', 'oldnails': 'met_iron_nails_european', 'oldnails2': 'met_iron_plates_nails',
     'kondo': 'horyuji_kondo_dad7565', 'kondo2': 'horyuji_kondo_dad7568', 'pagoda': 'horyuji_pagoda_dad7559', 'pagoda2': 'horyuji_kondo_pagoda_2022',
     'eaves': 'horyuji_kondo_tou_2019', 'roof': 'horyuji_lumo_7615', 'corridor': 'horyuji_lumo_7615', 'repair': 'horyuji_kondo_dad7568', 'temple': 'horyuji_kondo_tou_2019',
     'horyuold': 'horyuji_tamamushi_brackets', 'horyuold2': 'met_hyakumanto',
     'smithprint': 'met_hokusai_swordsmith', 'smithphoto': 'ironforge', 'smithphoto2': 'smithshop', 'smithmeiji': 'aic_hokusai_munechika', 'tools': 'whistlersmith',
     'tataraart': 'tatara_sankai_meibutsu_tetsuzan', 'river': 'tatara_sankai_meibutsu_tetsuzan',
     'wood': 'met_hokusai_totomi_sawyers', 'carpenter': 'met_hokusai_totomi_sawyers', 'hinoki': 'aic_hokusai_honjo_lumberyard', 'carpenter2': 'aic_hokusai_honjo_lumberyard',
     'forest': 'aic_hiroshige_fukagawa_kiba', 'riverboat': 'aic_hiroshige_fukagawa_kiba', 'tetsubin': 'met_tenmyo_kettle', 'yakushi': 'yakushiair', 'ise': 'iseair',
     'delhi': 'delhi_pillar_rijks_1870s', 'rainprint': 'shower',
     'smith': 'clip_nailwork', 'smith2': 'clip_edison_blacksmith_1893', 'forge': 'clip_lumiere_forgerons_1895', 'forge2': 'clip_nailwork', 'rain': 'clip_nps_rain_trace'}
STAMP = {'met_iron_nails_european': '参考：ヨーロッパの鉄釘 · 15〜16世紀', 'met_iron_plates_nails': '参考：釘を打った鉄の金具 · 15〜16世紀',
         'horyuji_tamamushi_brackets': '法隆寺の玉虫厨子 · 古い写真', 'met_hyakumanto': '百万塔 · 764〜770年ごろ',
         'met_hokusai_swordsmith': '北斎 · 刀鍛冶（摺物）· 1802年', 'ironforge': 'ライト原画 · 鉄の鍛冶場（版画）· 1773年', 'smithshop': '鍛冶屋の仕事場（版画）· 1771年',
         'aic_hokusai_munechika': '北斎 · 刀鍛冶 宗近 · 1805年ごろ', 'whistlersmith': 'ホイッスラー · 鍛冶屋 · 1895年', 'tatara_sankai_meibutsu_tetsuzan': '日本山海名物図会「鉄山」· 1754年',
         'met_hokusai_totomi_sawyers': '北斎 · 遠江山中（大木を挽く）· 1831年ごろ', 'aic_hokusai_honjo_lumberyard': '北斎 · 本所立川（材木置場）· 1831年ごろ',
         'aic_hiroshige_fukagawa_kiba': '広重 · 深川木場 · 1856年', 'met_tenmyo_kettle': '参考：鉄の茶釜（天明釜）· 16世紀', 'shower': '広重 · 大はしあたけの夕立 · 1857年',
         'delhi_pillar_rijks_1870s': 'デリーの鉄柱 · 19世紀の写真',
         'clip_nailwork': 'ソーガス製鉄所（米国）で釘を打つ', 'clip_edison_blacksmith_1893': 'エジソン社 · 鍛冶屋の場面 · 1893年',
         'clip_lumiere_forgerons_1895': 'リュミエール · 鍛冶屋 · 1895年', 'clip_nps_rain_trace': '参考映像 · 雨の森（米国）'}
def pick(role):
    k = R.get(role, role)
    while k in R and R[k] != k: k = R[k]
    return k
for i, s in enumerate(S):
    if '_role' in s:
        k = pick(s.pop('_role')); z0, z1 = s.pop('z0'), s.pop('z1')
        S[i] = PF(k, z0, z1, stamp=STAMP.get(k), **s) if k in A else CARD(*(s['text'].get(f) for f in ('title', 'caption') if s['text'].get(f)), bg=None)
    elif '_clip' in s:
        k = pick(s.pop('_clip')); S[i] = CLIP(k, stamp=STAMP.get(k), **s) if 'clip:' + k in A else CARD(*(s['text'].get(f) for f in ('title', 'caption') if s['text'].get(f)))
    if isinstance(S[i].get('bg'), dict) and str(S[i]['bg'].get('clip', '')).startswith('X_'): S[i]['bg'] = dict(S[i]['bg'], clip=pick(S[i]['bg']['clip'][2:])) if 'clip:' + pick(S[i]['bg']['clip'][2:]) in A else None
    if isinstance(S[i].get('bg'), dict) and S[i]['bg'].get('img') and S[i]['bg']['img'] not in A: S[i]['bg'] = dict(S[i]['bg'], img=pick(S[i]['bg']['img'])) if pick(S[i]['bg']['img']) in A else None
# cards over moving film (owner's note: real footage, not only stills) — line number → clip role
BGCLIP = {11: 'smith2', 12: 'smith2', 14: 'forge2', 16: 'forge', 17: 'forge', 96: 'forge', 102: 'smith', 103: 'smith', 106: 'smith2', 165: 'forge2', 170: 'forge2',
          186: 'rain', 195: 'rain', 266: 'smith2', 269: 'forge', 271: 'forge', 290: 'smith', 292: 'smith', 300: 'forge2', 301: 'forge2', 304: 'smith', 306: 'smith'}
for n, role in BGCLIP.items():
    assert S[n - 1]['layout'] in ('card', 'rows'), (n, S[n - 1]['layout'])
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {19: '01', 46: '02', 75: '03', 132: '04', 158: '05', 182: '06', 216: '07', 240: '08', 260: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'wakugi'}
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
       'title': '法隆寺の和釘の謎', 'title_en': 'The Iron Nails of Horyu-ji', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）',
                   '写真・絵画・版画　' + '、'.join(artists) + 'ほか',
                   '　（パブリックドメイン・CC0：Wikimedia Commons、メトロポリタン美術館、シカゴ美術館）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED).replace('、米国国立公園局 ソーガス製鉄所、米国国立公園局', '、米国国立公園局'),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、法隆寺の釘を打った鍛冶や三条の現場そのものではありません',
                   '音声　VOICEVOX:青山龍星',
                   '和釘・木の中の釘・鍛冶の工程・炉・釘の表面と膜・お堂の断面・修理のふるい・',
                   'デリーの鉄柱・ローマ軍の釘の穴・値段の図は、台本をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
