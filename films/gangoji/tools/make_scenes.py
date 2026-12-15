#!/usr/bin/env python3
"""Scene assignment for 元興寺の飛鳥瓦の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; 藁は赤くない。土も赤くない。 is joined by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (bizen is this film's addition: a vessel with its marks — hidasuki, goma, sangiri, botamochi —, glazed vs yakishime in section,
the long climbing kiln, the firing curve, the rice field over the clay and the Jomon inlet, the surface under the microscope, the nested stack with straw —
all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only (The Met, the Art Institute of Chicago, Wikimedia Commons, Internet Archive) and GSI aerials; photos are chosen by role (R below).
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('gangoair', 'narawide', 'asukaair', 'asukawide', 'routewide')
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
def OBJ(k): return k in A and A[k]['z'] is None and k.split('_')[0] in ('met', 'cma', 'aic') and not any(w in k for w in ('print', 'screen', 'zeshin', '_photo_'))
def PF(img, z0=1.0, z1=.86, **kw):
    f = FULL(img)
    return P(img, None, (int(f * z0), int(f * z1)), **kw)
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

LX = 1250
def KW(mode, kicker=None, **kw): return {'layout': 'kawara', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def lbs(*a, x=LX, y=420, s=40, gap=64, al='left'):
    out = []
    for i, v in enumerate(a):
        t, h = (v, 0) if isinstance(v, str) else v
        out.append(LB(t, x, y + i * gap, s=s, hi=h, al=al))
    return out
def _L(l, kw, x=LX, y=420, s=40, al='left'):
    if 'labels' in kw: return kw.pop('labels')
    return lbs(*l, x=kw.pop('lx', x), y=kw.pop('ly', y), s=kw.pop('ls', s), al=al)
def roof(*l, k='屋根を正面から見る（模式図）', **kw):
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return KW('roof', k, labels=kw.pop('labels', [LB('　'.join(ls), 960, 890, s=38, hi=hi, al='center')] if ls else []), **kw)
def side(*l, k='丸瓦の並び（断面の模式図）', **kw):
    if kw.get('kind') == 'both' and 'labels' not in kw:
        ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
        kw['labels'] = [LB('　'.join(ls), 960, 880, s=38, hi=hi, al='center')] if ls else []
    return KW('side', k, labels=_L(l, kw, 200, 300, 38), **kw)
def make(st, *l, k='瓦づくり（模式図）', **kw): return KW('make', k, stage=st, labels=_L(l, kw), **kw)
def cloth(*l, k='瓦の裏側（模式図）', **kw): return KW('cloth', k, labels=_L(l, kw), **kw)
def shrink(*l, k='乾くと縮む（模式図）', **kw): return KW('shrink', k, labels=_L(l, kw, 1150, 420), **kw)
def pores(st, *l, k='瓦の中（拡大の模式図）', **kw): return KW('pores', k, stage=st, labels=_L(l, kw, 1200, 420, 38), **kw)
def comp(*l, k='瓦の中（拡大の模式図）', **kw):
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return KW('compare', k, labels=[LB('　'.join(ls), 960, 860, s=34, hi=hi, al='center')], **kw)
def rings(*l, k='禅室の木（年輪の模式図）', **kw): return KW('rings', k, labels=_L(l, kw, 1120, 380, 38), **kw)
def sort(*l, k='修理の庭（模式図）', **kw): return KW('sort', k, labels=_L(l, kw, 960, 330, 38, 'center'), **kw)
def prof(kind, *l, k='瓦を端から見る（模式図）', **kw): return KW('profile', k, kind=kind, labels=_L(l, kw, 960, 860, 36, 'center'), **kw)
def kiln(*l, k='窯（断面の模式図）', **kw): return KW('kiln', k, labels=_L(l, kw, 200, 300, 38), **kw)
STEPS = [{'label': '土を\n練る', 'col': '#9C7655'}, {'label': '桶型に\n巻いて叩く', 'col': '#C9A27A'}, {'label': '日陰で\n乾かす', 'col': '#D8C6A2'}, {'label': '窯で\n焼く', 'col': '#E0703A'}, {'label': '屋根に\n葺く', 'col': '#8D9095'}]
def steps(hi=None, **kw): return AZ('chain', '瓦ができるまで', steps=STEPS, hi=hi, dt=.22, **kw)
CHAIN = [{'label': 'よい瓦', 'col': '#A65A3E'}, {'label': 'よい\n葺き方', 'col': '#8D9095'}, {'label': '選ぶ目', 'col': '#D8C6A2'}, {'label': '捨てない\n心', 'col': '#C8A44A'}]
def chain(hi=None, **kw): return AZ('chain', '1400年をつないだ鎖', steps=CHAIN, hi=hi, dt=.3, **kw)
PEOPLE = [{'label': '土を\n選ぶ人', 'col': '#9C7655'}, {'label': '叩く人', 'col': '#C9A27A'}, {'label': '火を\n見る人', 'col': '#E0703A'}, {'label': '屋根に\n上る人', 'col': '#8D9095'}]
def people(hi=None, **kw): return AZ('chain', '瓦に関わる人々', steps=PEOPLE, hi=hi, dt=.25, **kw)
TH4 = [{'k': '説 1', 'name': '丁寧すぎた\n仕事'}, {'k': '説 2', 'name': '重なりが\n守った'}, {'k': '説 3', 'name': '選び抜かれた\n枚数'}, {'k': '説 4', 'name': '捨てられ\nなかった祈り'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E582 = ev(582, '禅室の木が伐られる', '年輪の調査', -1); E588 = ev(588, '瓦博士が伝わる', '法興寺の工事始まる', 1); E710 = ev(710, '平城京へ', '都が移る', -1); E718 = ev(718, '法興寺が奈良へ', '元興寺となる', 1)
def atl(evs, **kw): return TL('飛鳥から奈良へ', [570, 730], 20, list(evs), **kw)
M1674 = ev(1674, '桟瓦が生まれる', '大津・三井寺の瓦職人', 1); M2000 = ev(2000, '禅室の年輪を発表', '元興寺文化財研究所', -1); M2020 = ev(2020, 'ユネスコ無形文化遺産', '伝統建築工匠の技', 1)
def mtl(evs, **kw): return TL('瓦のその後', [1650, 2030], 50, list(evs), **kw)
GANGO = [34.6778, 135.8306]; ASUKA = [34.4787, 135.8202]
BG_G = B('gangoair', GANGO, 1600, .38)
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}
WEAKC = lambda n, name: CARD('だが、', 'この説を裏づける言葉は残っていない。', kicker=f'説 {n} · {name}')
PATCH = [3, 6, 2, 6]
OLD = dict(kind='mixed', patch=PATCH)
S = [
 # はじめに (1-19)
 PH('oldroof', text=T('1400年も前に焼かれた瓦', 'なぜ今も雨を防いでいるのか')),
 PH('tileend', text=T(None, '博物館のガラスケースの中の話ではない')),
 P('gangoair', GANGO, (700, 470), rings=[PL(GANGO, '元興寺', 1, r=60)], text=T('奈良の町なか', '元興寺の屋根')),
 PH('goku', text=T('国宝 極楽堂と禅室', '飛鳥時代の瓦が今も')),
 CL('roofs2', text=T('昨日の雨も', '去年の台風も')),
 make(1, '瓦とは、', ('土を焼いた板', 1)),
 pores('crack', '落とせば割れ', ('冬の寒さでひびが入る', 1)),
 PH('sangawara', text=T('家の瓦にも', '寿命がある')),
 CARD('100年もてば', '立派なもの。'),
 CARD('この瓦は', '1400年を越えた。', gold=1),
 PH('zen', text=T('しかも', 'ずっと同じ場所にいたわけではない')),
 P('routewide', [34.578, 135.825], (36000, 24000), rings=[PL(ASUKA, '飛鳥', -1, r=40), PL(GANGO, '奈良', 1, r=40)], routes=[RT(ASUKA, GANGO, '20キロほど', col='gold', dashed=1)], text=T('もとは飛鳥の寺', '20キロほど離れて')),
 P('narawide', GANGO, (6000, 4000), rings=[PL(GANGO, '元興寺', 1, r=50)], text=T('都が移るとき', '奈良へ運ばれ、載せ直された')),
 side(('下ろされ、運ばれ', 0), ('また葺かれた', 1), kind='gyoki', old=1),
 CARD('割れる機会なら、', 'いくらでもあった。'),
 PH('goku2', text=T('今回は', '元興寺の飛鳥瓦の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 赤い瓦の屋根 (20-49)
 CH('01', '赤い瓦の屋根', '同じ屋根で色が違う', B('oldroof', None, 1500, .4)),
 PH('goku', text=T('境内に立って', '屋根を見上げると')),
 roof('同じ屋根の上で、瓦の色が違う', kind='mixed', patch=PATCH, ring=False),
 roof(('整った灰色の瓦', 0), kind='hon'),
 roof(('赤みや黒ずんだ瓦が入り混じる一角', 1), **OLD),
 roof(('古い瓦が集められた所', 1), **OLD),
 PH('goku2', text=T('極楽堂の西側', '禅室の南側の東寄り')),
 CARD('違いは色だけではない。'),
 CARD('並べ方も', '違っている。'),
 side('今の寺でよく見る', ('本瓦葺き', 1), kind='hon'),
 side('丸瓦の端に段があり', ('次の瓦をはめ込む', 1), kind='hon', neck=1),
 side('継ぎ目が平らに', ('すっきりとした筋', 1), kind='hon'),
 side(('古い瓦には段がない', 1), kind='gyoki'),
 side('片方が細く', ('もう片方が太い', 1), kind='gyoki'),
 side('細い方に太い方をかぶせ', ('うろこのように重ねる', 1), kind='gyoki'),
 side(kind='both', k='2つの葺き方（断面の模式図）', labels=[]),
 PH('gyokiclose', text=T('行基は奈良時代の僧', '葺き方はその前からあった')),
 roof(('重なりが一段ずつ盛り上がる', 1), kind='gyoki', nrows=8),
 roof('低い光が当たると', ('凹凸がくっきり', 1), kind='gyoki', nrows=8, light=1),
 PH('oldroof', text=T('飛鳥の人々が', '見上げていた屋根')),
 cloth('瓦の裏側をのぞくと'),
 cloth(('布の目の跡', 1), zoom=1),
 make(2, '桶のような型に布', ('粘土を巻きつける', 1), arrows=False),
 make(2, '型から外しやすくする布が', ('土に模様を残した', 1)),
 cloth('1000年以上前の布地の跡', ('今も読み取れる', 1), zoom=1),
 PH('tileend2', text=T('瓦は数が多く', 'どれも似ている')),
 PH('buddha', text=T('仏像や巻物のようには', '語られない')),
 PH('buddha2', text=T('けれども仏像は', '屋根に守られてきた')),
 PH('oldroof2', text=T('その屋根を守ったのは', '瓦だった')),
 CARD('いちばん外側の、', 'いちばん厳しい場所に。', gold=1),
 # 02 飛鳥から来た職人 (50-82)
 CH('02', '飛鳥から来た職人', '瓦博士と日本最初の寺', B('asukaair', ASUKA, 1600, .4)),
 CARD('この瓦は、', 'いつ、どこから来たのか。'),
 atl([hi_(E588)], note='日本書紀'),
 MAP({'c': [35.2, 129.6], 'w': 18}, places=[PL([36.28, 126.91], '百済', -1, col='gold'), PL(ASUKA, '飛鳥', 1)], routes=[RT([36.28, 126.91], ASUKA, None, col='gold', dashed=1)], note='朝鮮半島の百済から'),
 PH('kusa', text=T('それまでの日本の屋根', '瓦で葺く習慣はなかった')),
 PH('kusa2', text=T('草や板や木の皮で', '葺かれていた')),
 P('asukaair', ASUKA, (700, 470), rings=[PL(ASUKA, '飛鳥寺', 1, r=60)], text=T('瓦博士の技で建てられた', '法興寺')),
 PH('asukadera', text=T('今の飛鳥寺', '日本で最初の本格的な寺')),
 PH('daibutsu', text=T('蘇我馬子が力を注いだ寺', '日本で初めて瓦が並ぶ')),
 PH('tileend', text=T('国土交通省の解説', '1400年以上前に百済の職人が作った')),
 atl([hi_(E588)], note='金堂などが整うまで何年も'),
 kiln(('飛鳥の里で', 0), ('窯の煙が上がり続けた', 1), temp='ok'),
 CL('adobe', text=T('土を運ぶ人', '薪を割る人')),
 people(),
 PH('kusa', text=T('初めて瓦の屋根を見た人々は', 'どんなに驚いただろう')),
 PH('asukadera2', text=T('草の屋根の野に', '土を焼いた重たい屋根')),
 CL('roofs', text=T('火の粉でも燃えず', '雨もしみ込みにくい')),
 PH('baekje', text=T('海を渡ってきた', '新しい技')),
 CARD('瓦の歴史は、', 'さらに長い。'),
 PH('han', text=T('中国 西周の宮殿の跡', '3000年ほど前の瓦')),
 PH('han2', text=T('近年の発掘では', 'およそ4000年前まで')),
 PH('tileend3', text=T('日本の瓦は', '長い流れのいちばん端で')),
 CARD('日本が初めて生み出した', '技ではない。'),
 PH('oldroof', text=T('それでも1400年たって', '今も屋根で働く瓦は多くない')),
 atl([E588, hi_(E710)]),
 atl([E588, E710, hi_(E718)]),
 P('routewide', [34.578, 135.825], (36000, 24000), rings=[PL(ASUKA, '飛鳥', -1, r=40), PL(GANGO, '奈良', 1, r=40)], routes=[RT(ASUKA, GANGO, None, col='gold', dashed=1)], text=T('飛鳥の建物の一部が解かれ', '瓦も一緒に運ばれた')),
 CL('todaiji_c', text=T('大仏が造られるより', '30年以上も前')),
 CARD('寺を移すなら、', '新しく焼けばよさそうなものだ。'),
 PH('tileend2', text=T('実際、奈良でも', '新しい瓦が焼かれた')),
 CARD('それでも人々は、', '飛鳥の古い瓦を捨てなかった。', gold=1),
 P('routewide', [34.578, 135.825], (36000, 24000), rings=[PL(ASUKA, '飛鳥', -1, r=40), PL(GANGO, '奈良', 1, r=40)], routes=[RT(ASUKA, GANGO, '20キロ', col='gold', dashed=1)], text=T('20キロの道を', '割らないように')),
 CARD('なぜ、', 'そこまでしたのだろうか。'),
 # 03 土が瓦になるまで (83-117)
 CH('03', '土が瓦になるまで', '練る・叩く・乾かす・焼く', B('kiln1', None, 1500, .4)),
 steps(),
 steps(hi=0),
 make(0, '砂が多すぎれば崩れ', ('粘りが強すぎれば割れる', 1)),
 CL('clay', text=T('ほどよい土を探し', '水を加えてよく練る')),
 make(0, '足で踏み、手で返し', ('空気を追い出す', 1)),
 make(0, '気泡が1つ残っただけで', ('焼くときに割れる', 1)),
 make(1, '練った土を', ('薄い板に整える', 1)),
 make(2, '布をかぶせた桶型に巻き', ('外側から叩いて締める', 1)),
 make(2, '叩くことで土の粒が詰まり', ('丈夫な板になる', 1)),
 make(3, '型から外し、縦に切り分け', ('ゆるく曲がった平瓦', 1)),
 steps(hi=2),
 shrink('急いで日に当てれば', ('表面だけが縮んでひび', 1)),
 CL('clay', start=18, text=T('日陰で、風を見ながら', 'ゆっくりと乾かす')),
 CL('roofs2', start=6, text=T('雨の多い季節には', '何日も待った')),
 shrink(('ひと回り小さくなる', 1)),
 shrink('土の中の', ('水が抜けるから', 1)),
 shrink('縮む分を', ('あらかじめ見込む', 1)),
 shrink('隙間ができるかどうかは', ('土を切る手の中で決まる', 1)),
 steps(hi=3),
 kiln('山の斜面のトンネルのような窯', ('何日も薪を燃やす', 1), temp='ok'),
 kiln('温度が低ければ', ('水を吸いやすい軟らかな瓦', 1), temp='low'),
 kiln('高すぎれば', ('ゆがみ、くっつく', 1), temp='high'),
 CL('kiln', start=20, text=T('温度計のない時代', '頼りは炎の色だけ')),
 PH('tileend3', text=T('焼き上がった瓦は', '重さも大きさも少しずつ違う')),
 steps(hi=4),
 side('下地に土を置き', ('瓦を据える', 1), kind='hon', soil=1),
 roof(('1つの屋根に何千枚', 1), kind='hon', cols=16, nrows=10),
 side('数枚がずれただけで', ('雨は中へ', 1), kind='hon', rain=1),
 people(hi=[0, 1]),
 people(hi=[2, 3]),
 CARD('どこか1か所でも手を抜けば、', '瓦は長くもたない。'),
 CARD('瓦の出来がわかるのは、', '何十年もたった後。'),
 CARD('作った本人は、', 'その答えを見届けられない。'),
 CARD('飛鳥の職人は、', '何を信じていたのだろう。', gold=1),
 # 04 屋根の上の敵 (118-151)
 CH('04', '屋根の上の敵', '凍害と年輪', B('snowroof', None, 1500, .4)),
 CARD('瓦にとって、', 'いちばん怖いものは何か。'),
 PH('snowroof', text=T('雨でも風でもなく', '冬の寒さ')),
 pores('dry', '焼き物の瓦には', ('目に見えない小さな穴が無数に', 1)),
 pores('wet', '雨が降れば', ('水がしみ込む', 1)),
 pores('ice', '夜の冷え込みで凍ると', ('体積が増える', 1)),
 pores('ice', ('内側から押し広げる', 1)),
 pores('wet', '昼に溶け', ('夜にまた凍る', 1), arrows=False),
 pores('crack', 'くり返すうちに', ('表面がはがれ、割れる', 1), flake=1),
 pores('crack', ('凍害', 1), flake=1),
 CARD('現代の材料の研究でも', '確かめられている。'),
 pores('ice', '試料を凍らせると', ('わずかに伸びる', 1)),
 pores('crack', '溶ければ縮むが', ('元へは戻らない', 1)),
 pores('crack', ('小さな傷が積もっていく', 1)),
 comp(('1000度と1100度：高い温度で焼いたほうが寒さに強い', 1)),
 comp('瓦の寿命は、水をどれだけ吸うか', wet=1),
 comp(('緻密な瓦は水を寄せつけにくい', 1), wet=1),
 comp('焼きの甘い瓦は水を抱え込む', wet=1),
 comp('見た目がそっくりでも', ('中の穴の多さで運命が違う', 1), wet=1),
 P('narawide', GANGO, (14000, 9300), rings=[PL(GANGO, '元興寺', 1, r=40)], text=T('奈良は', '盆地')),
 PH('snowroof2', text=T('冬の朝は', 'かなり冷え込む')),
 CARD('1400年の間に、', '何度凍りかけただろう。'),
 CARD('ひと冬に20回でも', number='2万', unit='回を超える'),
 CARD('もう1つ、', '現代の科学が教えてくれたこと。'),
 PH('zen', text=T('屋根の下の', '木の古さ')),
 rings('2000年', ('元興寺文化財研究所', 0), ('禅室の木の年輪を調べる', 1)),
 rings(('582年に伐られたとみられる木', 1), outer=1),
 atl([hi_(E582), E588], note='工事開始のわずか6年前'),
 rings('年輪でわかるのは', ('木が伐られた年', 1), '建てられた年ではない', outer=1),
 PH('zen2', text=T('飛鳥から来たのは', '瓦だけではなかった？')),
 side('古い木が古い瓦を支え', ('古い瓦が古い木を守る', 1), kind='gyoki', old=1, soil=1),
 P('gangoair', GANGO, (900, 600), rings=[PL(GANGO, '元興寺', 1, r=60)], text=T('奈良の町の', '真ん中に')),
 CARD('瓦はなぜ、', '耐えられたのか。'),
 th4(),
 # 05 丁寧すぎた仕事 (152-178)
 CH('05', '丁寧すぎた仕事', '説 1', B('tileend', None, 1500, .4)),
 th4('説 1', hi=0),
 CARD('見比べることのできる', '証拠がある。'),
 roof('飛鳥から運ばれた瓦と', ('奈良で焼かれた瓦', 1), **OLD),
 PH('tileend', text=T('飛鳥の瓦は', '磨かれてなめらか')),
 PH('tileend2', text=T('8世紀の奈良の瓦は', 'かなり荒削り')),
 CARD('理由は', '想像がつく。'),
 P('narawide', [34.69, 135.80], (14000, 9300), text=T('平城京', '宮殿も寺も一度に')),
 CARD('瓦は', 'いくらあっても足りない。'),
 CL('kiln', text=T('急いで', '大量に焼くしかない')),
 PH('asukadera', text=T('飛鳥の瓦は', '日本最初の寺の晴れ舞台')),
 pores('wet', '表面がなめらかなら', ('水は流れ落ちる', 1), dense=1),
 pores('wet', '磨くことで粒が詰まり', ('しみ込む隙間が減る', 1), dense=1),
 CARD('仕事場の様子を', '思い描いてみたい。'),
 CL('saggar', text=T('海を渡ってきた老いた職人', '乾きかけた瓦を膝に')),
 CL('saggar', start=14, text=T('手にした小石で', '表面を何度もこする')),
 CARD('若者には、', 'その意味がわからない。'),
 CARD('屋根に載せれば、', '誰にも見えなくなる所なのに。'),
 CARD('職人は何も言わず、', '水を1滴落としてみせる。'),
 CARD('水は玉になって、', 'すべり落ちていった。', gold=1),
 PH('tileend3', text=T('型から外した跡を', 'きれいに消すため？')),
 PH('asukadera2', text=T('寺にふさわしい姿に', '思いがけず雨に強い肌')),
 CARD('美しさを求めた仕事が、', '丈夫さを連れてきた。', gold=1),
 WEAK(1, '丁寧すぎた仕事'),
 roof(('奈良時代の荒削りな瓦も残っている', 1), **OLD),
 CARD('そちらも', number='1300', unit='年ほど'),
 CARD('急いで作った瓦まで', '残った訳を説明できない。'),
 # 06 重なりが守った (179-207)
 CH('06', '重なりが守った', '説 2', B('gyokiclose', None, 1500, .4)),
 th4('説 2', hi=1),
 side('行基葺きでは', ('1段ずつ重なり合う', 1), kind='gyoki'),
 side('段のついた今の丸瓦', ('はめ込むための細い首', 1), kind='hon', neck=1),
 side('形が複雑になれば', ('力が集まって欠けやすい', 1), kind='hon', neck=1),
 side(('段のない古い瓦は単純な形', 1), kind='gyoki'),
 side('弱い所が少なく', ('1枚だけ差し替えやすい', 1), kind='gyoki'),
 side('重なりが大きければ', ('下の瓦は上の瓦に隠れる', 1), kind='gyoki'),
 side(('雨に打たれるのは表に出た部分だけ', 1), kind='gyoki', rain=1),
 side(('互いにかばい合う並び方', 1), kind='gyoki', rain=1),
 side('瓦の下には', ('土が敷かれていた', 1), kind='gyoki', soil=1),
 side('しみた水を土が受け止め', ('晴れた日に逃がす', 1), kind='gyoki', soil=1, wet=1),
 side(('湿気がこもらず、凍る水も少ない', 1), kind='gyoki', soil=1, wet=1),
 CARD('屋根の上の光景を', '想像してみよう。'),
 CL('roofwork', start=20, text=T('夏の初め', '葺き手が瓦を据える')),
 CL('roofwork', start=28, text=T('下から次の瓦が', '手渡されてくる')),
 CARD('指ではじき、', '音を聞く。'),
 CARD('澄んだ音なら使い、', '濁った音なら脇へ。', gold=1),
 side('前の瓦にかぶせ', ('手のひらで押さえる', 1), kind='gyoki', n=4),
 side('動かないことを確かめ', ('次の1枚へ', 1), kind='gyoki', n=5),
 side(('風の強い日にも重なりが役に立つ', 1), kind='gyoki', wind=1),
 side('互いを押さえ', ('重さで踏みとどまる', 1), kind='gyoki', wind=1),
 CARD('重たい瓦は、', '屋根の上では頼もしい味方。'),
 CARD('しかし、', 'この説にも疑問は残る。', kicker='説 2 · 重なりが守った'),
 PH('gyokiclose', text=T('行基葺きの屋根は', 'かつて各地の寺に')),
 CARD('飛鳥の瓦を載せた屋根は、', 'ほとんど残っていない。'),
 CARD('葺き方が優れていたなら、', 'もっと残っていてよいはず。'),
 side(('後の時代は本瓦葺きが主流に', 1), kind='both'),
 CARD('職人たちは、', '新しい葺き方に利点を見ていた。'),
 # 07 選び抜かれた枚数 (208-234)
 CH('07', '選び抜かれた枚数', '説 3', B('oldroof2', None, 1500, .4)),
 th4('説 3', hi=2),
 CARD('瓦は屋根に', '固定されたままではない。'),
 CARD('100年か200年に1度は', '下ろされ、葺き直される。'),
 sort('まだ使えるもの、使えないもの'),
 sort('良いものは残し、割れたものは外す'),
 atl([E588, E710, hi_(E718)], note='選別の始まり'),
 PH('goku', text=T('解体修理のとき', 'まだ使える古い瓦を集めて葺いた')),
 roof(('偶然に残った姿ではない', 1), **OLD),
 roof(('選び、1か所にまとめて載せた人がいた', 1), **OLD),
 CARD('奈良時代以前の瓦', number='5000', unit='枚ほど'),
 CARD('その全てが', '飛鳥のものではない。'),
 CARD('気の遠くなるような', '選別の結果。', gold=1),
 CARD('修理の庭を', '思い浮かべてみたい。'),
 sort('むしろの上にずらりと'),
 CARD('棟梁が1枚ずつ取り上げ、', '木の槌で軽く叩く。'),
 CARD('新しい瓦に替えたほうが早い、', 'と若い者。'),
 sort('音のよい1枚を、右の山へ', left='右の山', right='左の山'),
 sort('夕方、右の山が少し高く', left='右の山', right='左の山'),
 roof('選び分けには', ('置き場所の工夫', 1), **OLD),
 side('同じ形でなければ', ('うまく重ならない', 1), kind='both'),
 roof(('段のない古い瓦は古い瓦どうしで', 1), **OLD),
 roof('赤い瓦が集まるのは', ('雨を漏らさないための判断', 1), **OLD),
 CARD('この見方にも、', '届かない所がある。'),
 CARD('選ばれるだけの瓦が', 'なければ始まらない。'),
 CARD('1400年たってなお', '澄んだ音のする瓦。'),
 CARD('その丈夫さはどこから？', '選別の話だけではわからない。'),
 # 08 捨てられなかった祈り (235-275)
 CH('08', '捨てられなかった祈り', '説 4', B('goku', None, 1500, .4)),
 th4('説 4', hi=3),
 CARD('丈夫だったからではなく、', '残したかったから。', gold=1),
 PH('asukadera', text=T('元興寺の前身は', '日本最初の本格的な寺')),
 PH('buddha', text=T('仏の教えが', '根を下ろした始まりの印')),
 P('routewide', [34.578, 135.825], (36000, 24000), rings=[PL(ASUKA, '飛鳥', -1, r=40), PL(GANGO, '奈良', 1, r=40)], routes=[RT(ASUKA, GANGO, None, col='gold', dashed=1)], text=T('ただ節約のため', 'だけではなかった？')),
 PH('daibutsu', text=T('始まりの寺の屋根を', '新しい都にも')),
 CARD('そう考えると、', '20キロの道のりにも納得がいく。'),
 PH('goku2', text=T('元興寺はその後', '長い苦しい時期を')),
 P('gangoair', GANGO, (1600, 1070), rings=[PL(GANGO, '元興寺', 1, r=50)], text=T('伽藍は失われ', '周りは町の家々に')),
 PH('naramachi', text=T('それでも極楽堂には', '庶民の信仰が集まった')),
 PH('hyakumanto', text=T('昭和の修理', '屋根裏などから数万点もの品')),
 PH('hyakumanto2', text=T('小さな塔や札に', '名もない人々の願い')),
 CARD('栄えた頃の瓦より、', '傾いた頃の瓦が大切に？'),
 CARD('新しいものを買えなければ、', '古いものを使い続ける。'),
 CARD('貧しさと信心が、', '瓦を守る側に働いた。', gold=1),
 CARD('奈良へ向かう道を', '思い描いてみよう。'),
 CL('cart', text=T('牛の引く車', '藁で包んだ瓦')),
 CL('cart', start=6, text=T('坂にさしかかると', '両側から荷を押さえる')),
 CARD('祖父が飛鳥の寺で', '働いていた者もいただろう。'),
 PH('heijo', text=T('都に着いて藁をほどいたとき', '瓦はどう迎えられたのか')),
 WEAKC(4, '捨てられなかった祈り'),
 CARD('瓦を運んだ理由を書いた記録は、', '見つかっていない。'),
 CARD('手間と費用を惜しんだだけ、', 'と言われれば言い返せない。'),
 CARD('当時の瓦は貴重な建材。', '使い回すのは当たり前。'),
 th4('4つの見方', hi=0),
 th4('4つの見方', hi=1),
 th4('4つの見方', hi=2),
 th4('4つの見方', hi=3),
 th4('4つの見方', hi=[0, 1, 2, 3]),
 CARD('どれか1つだけが', '正しいのではない。'),
 chain(hi=[0, 1]),
 chain(hi=[2, 3]),
 chain(),
 pores('dry', '瓦を切って調べれば', ('もっと詳しくわかるかもしれない', 1)),
 PH('oldroof', text=T('だが相手は', '国宝の屋根の現役の瓦')),
 CARD('簡単に', '傷つけるわけにはいかない。'),
 PH('oldroof2', text=T('わかりたい気持ちを抑え', '屋根の上に置いておく')),
 CARD('それもまた、', '瓦を敬う1つの形。', gold=1),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 09 音を聞く人たち (276-324)
 CH('09', '音を聞く人たち', '瓦のその後', B('miidera', None, 1500, .4)),
 PH('imado', text=T(None, '瓦は寺だけのものでは終わらなかった')),
 mtl([hi_(M1674)]),
 prof('hon'),
 prof('san'),
 CL('fire', text=T('火事に強い屋根', '町の家にも広がる')),
 PH('sangawara', text=T('瓦屋根と聞いて', '思い浮かべるのはこの形')),
 ROWS('瓦の産地', [('三州', '愛知'), ('淡路', '兵庫'), ('石州', '島根')]),
 PH('sangawara2', text=T('今も瓦の産地として', '知られる町')),
 PH('sangawara', text=T('けれども', '瓦屋根の家は減ってきた')),
 CARD('軽い屋根材が増え、', '家の形も変わった。'),
 PH('castle', text=T('古い寺や城の屋根を', '葺く技を守る人たち')),
 CARD('日本伝統瓦技術保存会', '奈良県生駒市に本拠', kicker='国の認定する保存団体'),
 CARD('時代ごとの瓦の', '実物大の図面で教える'),
 ROWS('時代ごとの形', [('飛鳥の形', ''), ('奈良の形', ''), ('鎌倉の形', '')]),
 CARD('それぞれに', '葺き方の勘どころが違う。'),
 mtl([M1674, hi_(M2020)]),
 ROWS('伝統建築工匠の技', [('木を組む技', ''), ('壁を塗る技', ''), ('屋根を葺く技', '', 1)]),
 CARD('建物を直しながら', '使い続けるための知恵。', gold=1),
 CARD('とはいえ、', '行く手は楽ではない。'),
 CL('roofwork', text=T('葺く仕事が減れば', '腕を磨く場も減る')),
 CARD('同じ建物の葺き替えは', '100年に1度あるかどうか。'),
 CL('timber', text=T('木で組んだ屋根の模型で', '何度も瓦を並べる')),
 sort('下ろした瓦を1枚ずつ確かめる'),
 CARD('叩いて音を聞き、', '指でひびを探す。'),
 CARD('最後に頼るのは、', '手と耳。', gold=1),
 PH('oldroof', text=T('飛鳥の瓦が戻されたときも', '音を聞いた人がいた')),
 CL('roofs', start=20, text=T('瓦屋根に雨の落ちる音', '聞きながら眠った夜')),
 CL('eaves', text=T(None, '軒先から落ちるしずく')),
 PH('snowroof', text=T(None, '雪の日に滑り落ちる重たい音')),
 CARD('屋根の上で何が起きているのか、', 'ふだん気にも留めない。'),
 CARD('気に留めずに暮らせることこそ、', '屋根が働いている証。', gold=1),
 PH('oldroof2', text=T('古い瓦に', '作った人の名は刻まれていない')),
 PH('baekje', text=T('百済から来た職人か', 'その技を習った若者か')),
 CARD('その人の仕事が、', '1400年の雨を防いできた。', gold=1),
 CARD('すごいと', '声高に言うことはない。'),
 PH('goku', text=T('屋根の下に立ち', '雨宿りをさせてもらう')),
 CARD('それだけで', '伝わるものがある。'),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=0),
 th4('あなたはどの説？', hi=1),
 th4('あなたはどの説？', hi=2),
 th4('あなたはどの説？', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'コメント欄で'),
 COMMENT('瓦のお仕事や瓦屋根の思い出も', '心よりお待ちしています'),
 P('gangoair', GANGO, (700, 470), rings=[PL(GANGO, '元興寺', 1, r=60)], text=T('元興寺の境内で', '屋根の色の違いを探してみてください')),
 PH('oldroof', text=T('赤みを帯びた1枚は', '聖徳太子の頃の空を知っている')),
 COMMENT('高評価とチャンネル登録を', 'お願いいたします'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]
# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py'), encoding='utf-8').read())
# more pictures (owner's note: brighter, more photos that match the words): line number → picture role, the card's words kept as the caption
EXTRA = {}
for n, role in EXTRA.items():
    c = S[n - 1]
    if '_role' in c: print('role', n, c['_role'], '->', role); c['_role'] = role; continue
    assert c['layout'] == 'card', (n, c['layout']); ls = [l if isinstance(l, str) else l[0] for l in c['lines']]
    S[n - 1] = PH(role, text=T(*ls[:2]) if len(ls) > 1 else T(None, ls[0]))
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
BGCLIP = {9: 'roofs', 10: 'roofs', 15: 'roofs', 17: 'chionin', 18: 'chionin', 27: 'honganji', 28: 'honganji', 51: 'toji', 68: 'roofs2', 72: 'toji', 78: 'todaiji_c',
          80: 'deer', 82: 'deer', 113: 'clay', 114: 'kiln', 115: 'roofwork', 116: 'roofwork', 117: 'roofs', 150: 'roofs2', 154: 'honganji', 158: 'kiln', 160: 'kiln',
          168: 'saggar', 169: 'saggar', 170: 'saggar', 171: 'saggar', 176: 'roofs2', 177: 'roofs2', 178: 'roofs2', 196: 'roofwork', 197: 'roofwork', 201: 'roofwork',
          203: 'roofs', 204: 'roofs', 205: 'roofs', 207: 'honganji', 210: 'roofwork', 211: 'roofwork', 219: 'roofs', 220: 'roofs', 221: 'roofs', 223: 'roofwork', 224: 'roofwork',
          232: 'roofs2', 233: 'roofs2', 234: 'roofs2', 237: 'chionin', 243: 'chionin', 248: 'chionin', 249: 'plough', 250: 'chionin', 251: 'cart', 254: 'cart', 256: 'cart',
          257: 'cart', 258: 'cart', 259: 'cart', 265: 'roofs', 271: 'toji', 273: 'toji', 274: 'toji', 275: 'toji', 284: 'roofs', 285: 'roofs', 286: 'roofs', 288: 'roofwork',
          290: 'roofwork', 291: 'roofwork', 294: 'timber', 295: 'timber', 297: 'roofwork', 300: 'roofwork', 301: 'roofwork', 306: 'roofs', 307: 'roofs', 310: 'chionin',
          311: 'chionin', 313: 'chionin', 324: 'roofs'}
for n, role in BGCLIP.items():
    if S[n - 1]['layout'] not in ('card', 'rows'): print('bgclip skip', n, S[n - 1]['layout']); continue
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {20: '01', 50: '02', 83: '03', 118: '04', 152: '05', 179: '06', 208: '07', 235: '08', 276: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'bizen', 'kawara'}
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
       'title': '元興寺の飛鳥瓦の謎', 'title_en': 'The Asuka Roof Tiles of Gangoji', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）',
                   '写真・絵画・版画　' + '、'.join(artists) + 'ほか',
                   '　（パブリックドメイン・CC0：Wikimedia Commons、メトロポリタン美術館、シカゴ美術館）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED).replace('、米国国立公園局 ソーガス製鉄所、米国国立公園局', '、米国国立公園局'),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、元興寺や飛鳥の瓦そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '屋根・瓦の断面・瓦づくり・窯・瓦の中の穴と氷・年輪・修理の庭の図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
