#!/usr/bin/env python3
"""Scene assignment for 奈良墨 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; no joins), in order → scenes.json.
Layouts: index.html `L.*` (sumi is this film's addition: an ink stick (new / worn / cracked), an inkstone with the stick circling and the pool darkening,
soot grains magnified (dry, wrapped in glue, even or uneven, light), glue as chains cut by water over the years, oil lamps with clay lids catching soot,
a pine-burning hut, iron-gall ink browning beside soot ink, water leaving the stick, diluted swatches, the working season — all schematics without figures;
aizome (chain) is reused from the 阿波藍 film). Pictures and film: public domain / CC0 only; photos are chosen by role (roles.py)."""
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

def SM(mode, kicker=None, **kw): return {'layout': 'sumi', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=240, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def side(l, X=1180, Y=440):   # labels stacked on the right of a drawing placed left
    return [LB(v if isinstance(v, str) else v[0], X, Y + i * 74, s=44, hi=not isinstance(v, str), al='left') for i, v in enumerate(l)]
def stk(*l, k='墨（模式図）', **kw): return SM('stick', k, cx=700, labels=side(l), **kw)
def stk2(a, b, *l, k='墨（模式図）', **kw): return SM('stick', k, two=[a, b], labels=one(l), **kw)
def grind(*l, k='硯で墨を磨る（模式図）', **kw): return SM('grind', k, cx=700, labels=side(l), **kw)
def parts(state, *l, k='墨の粒（拡大の模式図）', **kw): return SM('parts', k, state=state, labels=one(l), **kw)
def parts2(a, b, *l, k='墨の粒（拡大の模式図）', **kw): return SM('parts', k, two=[a, b], labels=one(l), **kw)
def sizes(hi=None, *l, k='煤の粒の大きさ（模式図）', **kw): return SM('parts', k, sizes=1, hi=hi, labels=one(l), **kw)
def chain(years, anim=4, *l, k='膠の鎖（模式図）', **kw): return SM('chain', k, years=years, anim=anim, labels=one(l, 230), **kw)
def lamp(n=3, *l, k='灯火で煤を採る（模式図）', **kw): return SM('lamp', k, n=n, labels=one(l), **kw)
def hut(k='松を燃やす小屋（模式図）', **kw): return SM('hut', k, **kw)
def fade(hi=None, anim=5, k='黒いインクの年月（模式図）', **kw): return SM('fade', k, hi=hi, anim=anim, **kw)
def water(k='墨の中の水（模式図）', **kw): return SM('water', k, **kw)
def swatch(hi=None, pair=None, k='薄めた墨の色（模式図）', **kw): return SM('swatch', k, hi=hi, pair=pair, **kw)
def season(k='墨づくりの季節（模式図）', **kw): return SM('season', k, **kw)
def dry(hi=None, k='墨を乾かす（模式図）', **kw): return SM('dry', k, hi=hi, **kw)
BLUEBROWN = [{'n': '青墨', 'sub': '青みのある黒', 'c': [28, 36, 52]}, {'n': '茶墨', 'sub': '茶色みのある黒', 'c': [44, 30, 20], 'tint': [0, -4, -14]}]

TH4 = [{'k': '説 1', 'name': 'ゆっくり\n変わる膠'}, {'k': '説 2', 'name': 'そろわなく\nなる粒'}, {'k': '説 3', 'name': '抜けていく\n水'}, {'k': '説 4', 'name': '人が育てた\n値打ち'}]
def th4(kicker='古い墨が良いとされる理由', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def WK(n, name, *lines): return CARD(*lines, kicker=f'説 {n} · {name}')
MAT = [{'label': '煤', 'sub': '油や松を燃やす', 'col': '#1A1715'}, {'label': '膠', 'sub': '動物の皮を煮る', 'col': '#C99A4E'}, {'label': '香り', 'sub': '少しだけ', 'col': '#C9B6D8'}]
def mat(hi=None, **kw): return AZ('chain', '墨の材料', steps=MAT, hi=hi, dt=.35, **kw)
STEPS = [{'label': '煤を\n採る', 'sub': '灯火・松', 'col': '#1A1715'}, {'label': '膠を\n溶かす', 'sub': '湯せん', 'col': '#C99A4E'}, {'label': '練る', 'sub': '手と足で', 'col': '#4A3D36'},
         {'label': '型に\n入れる', 'sub': '木の型', 'col': '#8A6A48'}, {'label': '乾かす', 'sub': 'ゆっくり', 'col': '#5E6468'}, {'label': '仕上げ', 'sub': '磨く・色を差す', 'col': '#E8C25A'}]
def steps(hi=None, **kw): return AZ('chain', '墨の作り方', steps=STEPS, hi=hi, dt=.22, **kw)
GOOD = [{'label': '良い煤', 'sub': '', 'col': '#1A1715'}, {'label': '良い膠', 'sub': '', 'col': '#C99A4E'}, {'label': '良い練り', 'sub': '', 'col': '#4A3D36'}, {'label': '良い蔵', 'sub': '', 'col': '#8A6A48'}]
def good(hi=None, **kw): return AZ('chain', '時間を味方につける条件', steps=GOOD, hi=hi, dt=.3, **kw)
ROOT = [{'label': '灯明の\n煤', 'sub': '煤の源', 'col': '#1A1715'}, {'label': '写経の\n需要', 'sub': '大きな注文', 'col': '#8A6A48'}, {'label': '町の\n墨屋', 'sub': '代々の商い', 'col': '#E8C25A'}]
def roots(hi=None, **kw): return AZ('chain', '奈良に墨が残った理由', steps=ROOT, hi=hi, dt=.35, **kw)
E610 = ev(610, '曇徴が来る', '紙と墨を作る（日本書紀）', 1); E710 = ev(710, '都が奈良へ', '平城京', -1); E794 = ev(794, '都が京都へ', '平安京', 1)
E1400 = ev(1400, '二諦坊で油煙墨', '1390〜1428年ごろと伝わる', -1); E1580 = ev(1580, '奈良に墨屋', '天正年間（のちの古梅園）', 1); ENOW = ev(2000, '今', '固形墨の9割以上が奈良', -1)
def ntl(evs, **kw): return TL('奈良の墨の歩み', [550, 2050], 100, list(evs), **kw)
ALL = [E610, E710, E1400, E1580, ENOW]
def ntl_hi(*which): return ntl([hi_(e) if e in which else e for e in ALL])
SHARE = BARS('日本で作られる固形の墨', [('奈良', 90, '9割以上', True), ('ほかの産地', 10, '1割未満', False)])

EASIA = {'c': [36.0, 130.0], 'w': 26}
KINKI = {'c': [35.2, 136.2], 'w': 9}
NARA = [34.68, 135.83]; KYOTO = [35.01, 135.77]; ASUKA = [34.47, 135.82]; PYONG = [39.02, 125.75]; GYEONGJU = [35.84, 129.21]
def PH(role, z0=1.0, z1=.86, **kw):
    if 'caption' in kw: kw['text'] = dict(kw['text'], caption=kw.pop('caption'))
    return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def MP(view, kicker=None, pins=(), caption=None, **kw):
    pl = []
    for p in pins:
        p = dict(p); hi = p.pop('hi', None); pl.append(dict(p, col='gold') if hi else p)
    return MAP(view, places=pl, note=(kicker or '') + ('　' + caption if caption else ''), **kw)
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}
S = [
 # はじめに (1-19)
 PH('old_tools', text=T('道具というものは', '古くなるほど傷んでいく')),
 PH('sumi_hero', text=T('それなのに、なぜ墨だけは', '古いほど値打ちが上がるのか')),
 CARD('包丁は、', '研がなければ切れなくなる。'),
 PH('brushes', text=T('筆の穂先はすり切れ', '紙は黄ばんでいく')),
 CARD('新しいほうが良い。', 'それが、たいていの道具の決まり。'),
 PH('sumi2', text=T('ところが墨の世界では', 'その決まりが通らない')),
 PH('old_ink', text=T('何十年も前に作られた墨', '古墨（こぼく）')),
 stk2({'label': '作りたての墨'}, {'label': '寝かせた墨', 'worn': .5, 'hi': 1}, ('同じ店の同じ墨でも、寝かせたものに高い値', 1)),
 CARD('墨の材料は、', '驚くほど単純だ。'),
 mat(hi=[0, 1]),
 mat(hi=2),
 PH('sumi3', text=T('たったそれだけの黒い塊が', 'なぜ年月とともに良くなるのか')),
 CARD('もう1つ、', '不思議なことがある。'),
 SHARE,
 MP(KINKI, kicker='奈良と京都', pins=[PL(NARA, '奈良', 1, hi=True), PL(KYOTO, '京都', 1)], caption='都が移って1000年以上'),
 PH('nara_hero', text=T('今回は', '奈良の墨が秘めた時間の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 黒い塊の正体 (20-56)
 CH('01', '黒い塊の正体', '墨とは何か'),
 PH('sumi4', text=T('まず', '墨とは何か')),
 parts('glue', ('煤と膠を練り合わせて固めたもの', 1)),
 CL('candle', text=T('煤', 'ものが燃えるときに出る黒い粉')),
 lamp(1, '火に皿をかざすと、裏が黒く曇る', anim=4, k='皿の裏の煤（模式図）'),
 lamp(1, ('この黒が、墨の色の正体', 1), soot=1, k='皿の裏の煤（模式図）'),
 parts('dry', '煤だけでは、水に溶けない'),
 parts('dry', '乾けば粉になって落ちる', fall=1),
 PH('glue', text=T('そこで登場するのが', '膠（にかわ）')),
 PH('cattle', text=T('牛などの皮や骨を煮て', '取り出す糊')),
 CARD('温めると溶け、', '冷えると固まる。'),
 parts('glue', ('粒を1つずつ包み、水に散らばらせる', 1)),
 grind('硯で墨を磨ると', ('水が少しずつ黒く', 1), anim=5),
 parts('glue', '膠が煤の粒を連れて、水の中へ'),
 parts2({'state': 'dry', 'label': '膠がないと', 'sub': 'ただの煤の塊'}, {'state': 'glue', 'label': '膠があると', 'sub': '水に散らばる', 'hi': 1}),
 CARD('膠という糊は、', '世界の言葉に残っている。'),
 CARD('細かな粒が水に散らばって沈まない状態', '化学では「コロイド」', kicker='コロイド'),
 CARD('膠を意味するギリシャ語から', 'とられた言葉', kicker='コロイド（colloid）'),
 PH('graham', text=T('19世紀イギリスの化学者', '膠のようにふるまう物質に名前')),
 PH('sumi5', text=T('墨は1000年以上前から', '黒を操ってきた道具')),
 PH('gall_ms', text=T('ヨーロッパ', '没食子インク')),
 PH('oakgall', text=T('木にできるこぶの成分に', '鉄を混ぜて作る')),
 fade(),
 fade(hi=0, anim=.3),
 PH('gall_ms2', text=T('古い手紙や楽譜を守る人たち', '今もこの傷みに頭を悩ませる')),
 fade(hi=1, anim=.3),
 PH('shosoin', text=T('正倉院に伝わる墨', '1300年を経ても変わらない')),
 CARD('墨は、', '時間に負けない黒だった。', gold=1),
 swatch(),
 swatch(),
 swatch(hi=0),
 swatch(hi=1),
 CL('fire', text=T('燃やすものが違えば', '黒の性格も変わる')),
 PH('ledger', text=T('墨は手紙や帳面の', 'ためだけではなかった')),
 PH('sutra1', text=T('経典を写し、水墨画を描き', '版木で本を摺る')),
 PH('suiboku', text=T('この国の文字と絵の多くは', '墨の黒で残されてきた')),
 CARD('この黒い塊は、', 'いつ日本にやってきたのか。'),
 # 02 寺の灯明から (57-90)
 CH('02', '寺の灯明から', '墨のふるさと'),
 ntl_hi(E610),
 PH('shoki', text=T('日本書紀　推古天皇18年', '高句麗から僧・曇徴')),
 MP(EASIA, kicker='610年', pins=[PL(PYONG, '高句麗', -1), PL(ASUKA, '飛鳥', 1, hi=True)], routes=[RT([PYONG, [37.5, 126.6], [35.0, 129.0], [34.0, 131.0], [34.4, 133.5], ASUKA], None, col='gold', dashed=1)]),
 CARD('曇徴は、', '紙と墨を作ることができた。', kicker='日本書紀'),
 ntl_hi(E610),
 PH('ink_old', text=T('墨そのものは', 'それより前から使われていたはず')),
 CARD('作り方を知る人が', '名前とともに記された、初めての記録'),
 ntl_hi(E710),
 PH('sutra2', text=T('役所では文書', '寺では経典')),
 CL('writing', text=T(None, '墨はいくらあっても足りなかった')),
 PH('shosoin2', text=T('正倉院', '今も十数挺の墨が伝わる')),
 MP(EASIA, kicker='新羅から運ばれた墨', pins=[PL(GYEONGJU, '新羅', -1), PL(NARA, '奈良', 1, hi=True)], caption='表面に工房の印', routes=[RT([GYEONGJU, [35.0, 129.3], [34.0, 131.0], [34.4, 133.5], NARA], None, col='gold', dashed=1)]),
 PH('ink_cake1', text=T('ほかの多くは', '国内で作られた墨')),
 CL('forest', text=T('この頃の墨は', '松煙墨が中心')),
 hut(),
 ntl_hi(E1400),
 ntl_hi(E1400),
 PH('kofukuji', text=T('奈良・興福寺', '僧坊「二諦坊（にたいぼう）」')),
 lamp(3, ('灯明の煤を集めて墨にする', 1), anim=4),
 CL('lamps', text=T('仏前を照らす油の火が', '灯明の覆いを黒く染める')),
 sizes(0, ('松の煤よりも細かい、艶のある黒', 1)),
 PH('nanto', text=T('奈良の油煙墨', '南都油煙')),
 MP(KINKI, kicker='南都＝奈良', pins=[PL(NARA, '南都（奈良）', 1, hi=True), PL(KYOTO, '京都', 1)]),
 PH('kukai', text=T('言い伝え', '弘法大師空海が製法を伝えた？')),
 CARD('中国で油煙墨が作られ始めたのは', '空海の時代より後だという指摘', kicker='伝説と見るのが自然'),
 ntl_hi(E1580),
 PH('nara_street', text=T('400年以上たった今も', '奈良で墨を作り続けている')),
 roots(hi=2),
 SHARE,
 CL('nara', text=T('都が去っても', '墨の火だけは奈良で灯り続けた')),
 CARD('なぜ、', '奈良だったのか。'),
 CARD('なぜ古い墨ほど', '良いとされるのか。', gold=1),
 PH('ink_cake2', text=T('答えを探す前に', '墨がどれほど手のかかる品か')),
 # 03 冬だけの仕事 (91-134)
 CH('03', '冬だけの仕事', '墨の作り方'),
 season(),
 PH('glue2', text=T('理由は', '膠にある')),
 season(center='暑いと膠が腐る', center2='動物の皮から取ったもの'),
 CARD('夏に練った墨は、', 'においを放ち、形を保てない。'),
 PH('snow1', text=T(None, '息が白くなる季節を待って')),
 steps(0),
 lamp(3, '皿に油、灯心に火', soot=.15),
 lamp(3, ('土器のふたの煤を、はけで集める', 1), soot=.9, brush=1),
 CARD('火が強すぎれば、粒が粗く', '弱すぎれば、量が採れない'),
 CL('flame', text=T('炎の揺れを見ながら', '灯心を整える')),
 lamp(5, ('いくつもの皿の火を、1人で見守る', 1), soot=.6),
 PH('tiangong1', text=T('松煙墨の煤は', 'また違う採り方'), caption='天工開物（1637年）の松煙の図'),
 hut(),
 PH('tiangong2', text=T('小屋の奥ほど', '細かい煤がたまる'), caption='天工開物の図'),
 steps(1),
 PH('glue3', text=T('湯せんで溶かした膠に', '煤を混ぜ合わせる')),
 steps(2),
 CARD('煤と膠は最初、', 'なかなかなじまない。'),
 CL('knead', text=T('手と足を使い', '全身の重みで練り上げる')),
 parts2({'state': 'bare', 'label': '行き渡らないと', 'sub': '磨ったときにむら'}, {'state': 'glue', 'label': '1粒ずつ膠で包む', 'hi': 1}),
 PH('plum', text=T('龍脳や梅の花のような', '香りを少し加える')),
 grind(('磨ったときに漂う香り', 1), scent=1, dark=.85),
 steps(3),
 PH('ink_cake3', text=T('型から出したばかりの墨は', '水を多く含んでやわらかい')),
 dry(),
 dry(hi=1),
 steps(5),
 PH('ink_gold', text=T('最後に', '文字や絵に色を差して仕上がる')),
 steps(0),
 steps(1),
 steps(2),
 steps(3),
 steps(4),
 CL('craft', text=T(None, 'どの工程にも、季節と手の加減')),
 CARD('1人の人が一代で', 'すべて思いつけたとは考えにくい。'),
 PH('ink_cake4', text=T('何百年もの失敗と工夫が', '黒い塊の中に積み重なっている')),
 CL('lab', text=T('現代の研究は', '黒の正体を細かく見えるように')),
 PH('microscope', text=T('電子顕微鏡で', '煤の粒の大きさを測る')),
 sizes(None, 'ある報告による粒の大きさ'),
 CARD('1ナノメートルは、', '1ミリの100万ぶんの1', kicker='ナノメートル'),
 swatch(),
 CARD('その粒と膠が、', '年月とともにどう変わるのか。'),
 th4(),
 # 04 ゆっくり変わる膠 (135-160)
 CH('04', 'ゆっくり変わる膠', '説 1'),
 th4(hi=0),
 chain(0, .3, ('膠は、たんぱく質でできている', 1)),
 chain(50, 5, '水があると、少しずつ切れて短く'),
 water(ptext='乾いたように見えても', note='わずかな水が残る', anim=.3, years=0),
 chain(30, 4, ('何年もかけて、膠の鎖を切っていく', 1)),
 chain(0, .3, '新しい墨は、膠の力が強い'),
 CL('brush', text=T('新しい墨', '磨ると粘り、筆に重くからみつく')),
 PH('calli1', text=T(None, '黒がやや硬く見える')),
 chain(30, 3, ('鎖が短くなると、墨はさらりと伸びる', 1)),
 PH('calli2', text=T('にじみの奥行き', '黒の中の透明な深み')),
 chain(5, 3, ('粘りが最も大きく落ちるのは、作って3〜5年', 1), fast=1),
 CARD('墨の本来の色が出てくるのは', '5年目くらいから', kicker='ある資料'),
 CARD('使いどころは、', '30年から50年', kicker='古い研究の紹介', gold=1),
 PH('lesson', text=T('思い浮かべてみたい', '書道の教室')),
 PH('ink_wrapped', text=T(None, '引き出しの奥から、包みを1つ')),
 stk(('角の丸くなった墨', 1), worn=.7),
 grind('硯に当てて', 'ゆっくりと円を描く', dark=.6),
 CARD('なぜ新しい墨を', '使わないの？'),
 CL('brush2', text=T(None, '筆を取って、1本の線を引いた')),
 PH('calli3', text=T(None, '乾いた線の縁が、かすかに青く')),
 WK(1, 'ゆっくり変わる膠', 'だが、この説にも', '弱点がある。'),
 WK(1, 'ゆっくり変わる膠', '膠が切れて短くなるのは', 'どの墨にも同じように起こるはず'),
 stk2({'label': '良くなる墨', 'worn': .4, 'hi': 1}, {'label': '質が落ちる墨', 'worn': .4, 'crack': 1}, '古くなっても'),
 stk('保管によっては', ('ひびが入る', 1), '書きにくくなる', crack=1),
 WK(1, 'ゆっくり変わる膠', '膠の変化だけでは', '良い古墨との差を説明しきれない'),
 # 05 そろわなくなる粒 (161-187)
 CH('05', 'そろわなくなる粒', '説 2'),
 th4(hi=1),
 parts2({'state': 'even', 'label': '作りたて'}, {'state': 'mixed', 'label': '年月を経ると', 'hi': 1}, '年月が粒の並び方を変える'),
 parts('even', '作りたて：膠が粒を均一に包む'),
 parts('even', '同じ大きさのまま、きれいにそろう'),
 parts('even', ('どこか平らに見える黒', 1), light=1),
 parts('mixed', '膠の力が弱まると、粒が寄り集まる'),
 parts('mixed', ('粒の大きさに差が生まれる', 1)),
 parts('mixed', ('光がさまざまな方向にはね返る', 1), light=1),
 parts2({'state': 'even', 'label': '光をはね返す'}, {'state': 'mixed', 'label': '吸い込むような黒', 'hi': 1}, light=1),
 swatch(hi=0),
 PH('blue_ink', text=T('年を経るほど青みが増す', '青墨（せいぼく）')),
 PH('nara_sutra', text=T('正倉院に残る松煙墨の書', '青みがかった黒')),
 CARD('1000年を超える時間が', '黒を青へと、少しずつ', gold=1),
 CARD('書の世界には', '黒を呼び分ける言葉が多い'),
 swatch(pair=BLUEBROWN, k='黒の呼び分け（模式図）'),
 PH('calli4', text=T('同じ黒を何通りにも', '見分ける目があった')),
 PH('scroll1', text=T('想像してみよう', '秋の夕方の仕事場')),
 PH('scroll2', text=T('表具の職人が', '古い掛け軸を光にかざす')),
 swatch(pair=BLUEBROWN, k='見る角度で変わる黒（模式図）'),
 PH('calli5', text=T('新しい墨で書いた練習の紙', 'どこか薄く平たい')),
 PH('scroll3', text=T(None, '古いほうの紙の端を、そっと')),
 WK(2, 'そろわなくなる粒', 'だが、この説にも', '弱点がある。'),
 WK(2, 'そろわなくなる粒', 'くわしく測った研究は', '今回調べた範囲では多くなかった'),
 WK(2, 'そろわなくなる粒', '説明の多くは', '墨を作る会社や、墨を扱う店のもの'),
 WK(2, 'そろわなくなる粒', '厚みのある黒と感じるかには', '見る人の目も入り込む'),
 WK(2, 'そろわなくなる粒', '値打ちのすべてと言い切るには', 'まだ確かめる材料が足りない'),
 # 06 抜けていく水 (188-212)
 CH('06', '抜けていく水', '説 3'),
 th4(hi=2),
 water(anim=4, years=5),
 water(ptext='重さのおよそ2割', note='と説明する店もある', anim=.3, years=0),
 CARD('乾かす工程を経ても、', '中にはまだ水が残る。'),
 water(ptext='軽く硬く締まっていく', anim=5, years=5),
 CARD('小さな墨ほど早く乾き', '大きな墨ほど時間がかかる'),
 grind(('同じ調子で磨れる', 1), dark=.8),
 grind('濃さが安定する', dark=.8),
 CARD('柔らかいところと硬いところ', 'その差がなくなる'),
 PH('ink_cake5', text=T('書く人にとっては', '何より扱いやすい墨')),
 CARD('固形の墨は、', '呼吸をしている。', gold=1),
 CARD('乾いた後も、膠は', '空気の湿り気を吸ったり吐いたり'),
 season(center='冬には乾く', center2='梅雨には少し湿る', on=[12, 1, 2], hot=[6, 7], k='墨の1年（模式図）'),
 CARD('その繰り返しが', '変化をごくゆっくり進める'),
 PH('kura', text=T('思い描いてみたい', '蔵の中の景色')),
 PH('kiri', text=T('古い墨屋の2階', '桐の箱が天井まで')),
 PH('ink_set', text=T(None, '紙に包まれた墨が、整然と')),
 stk('指先で', ('はじいて音を聞く', 1), worn=.2),
 stk('乾いた、澄んだ音', worn=.2),
 CARD('「まだ早いな」'),
 WK(3, '抜けていく水', 'だが、この説にも', '弱点がある。'),
 WK(3, '抜けていく水', '水が抜けるのは', '多くの場合、ここ数年のうち'),
 WK(3, '抜けていく水', 'それならば', '30年も50年も寝かせる理由にはならない'),
 WK(3, '抜けていく水', '扱いやすくなることと、黒が深くなることは', '別の話なのかもしれない'),
 # 07 人が育てた値打ち (213-235)
 CH('07', '人が育てた値打ち', '説 4'),
 th4(hi=3),
 PH('scholar', text=T('古墨の値打ちは', '人の目と記憶が育てた')),
 PH('cn_ink1', text=T('中国', '名のある墨は宝物')),
 PH('cn_ink2', text=T('皇帝や文人が', '名墨を集め、飾ることさえ')),
 PH('cn_ink3', text=T(None, 'その文化は日本にも伝わる')),
 PH('ink_box', text=T('箱に由来を書き添え', '代々伝えられた')),
 PH('ink_decor', text=T('奈良の墨屋は', '凝った絵や文字を彫り込んだ')),
 stk(('使えばなくなる品', 1), worn='anim'),
 CARD('何十年前の名品となれば、', 'もう同じものは作れない。'),
 CARD('希少さは、', '値打ちを生む。', gold=1),
 PH('calli6', text=T('良い墨を残した書家の作品が', '評価されれば')),
 PH('calli7', text=T('古墨を磨ると', '昔の名手と同じ黒が出る')),
 PH('winter', text=T('想像してみよう', '冬の座敷')),
 PH('ink_box2', text=T(None, '祖父が大切にしていた墨箱')),
 PH('ink_used', text=T(None, '使いかけの墨が何挺も')),
 stk('角がすり減り', ('金の文字がかすれる', 1), worn=.8),
 grind('祖父と同じように', ('磨ってみた', 1), anim=4),
 grind(('立ちのぼる香り', 1), scent=1, dark=.9),
 WK(4, '人が育てた値打ち', 'だが、この説にも', '弱点がある。'),
 WK(4, '人が育てた値打ち', '値打ちが人の思いだけで決まるなら', '書きぶりに違いはないことになる'),
 stk2({'label': '新しい墨'}, {'label': '古い墨', 'worn': .5, 'hi': 1}, ('作る人も書く人も「色は実際に違う」', 1)),
 WK(4, '人が育てた値打ち', '確かにある変化を', '気持ちの問題だけで片づけることはできない'),
 # 08 決着はついていない (236-261)
 CH('08', '決着はついていない', '4つの見方'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 th4(hi=[0, 1, 2, 3], note='どれか1つではない？'),
 CARD('膠と粒と水が、', '年月の中で少しずつ形を変える。'),
 PH('calli8', text=T('その違いに気づき', '大切にしてきた人がいる')),
 stk2({'label': '良くなる墨', 'worn': .4, 'hi': 1}, {'label': 'そうでない墨', 'worn': .4, 'crack': 1}, 'すべての墨が良くなるわけではない'),
 good(hi=[0, 1, 2, 3]),
 CARD('その全部がそろったときにだけ', '墨は時間を味方につける？', gold=1),
 CARD('奈良に墨が残った理由も、', '1つには絞れない。'),
 roots(hi=[0, 1]),
 roots(hi=2),
 roots(),
 PH('todaiji', text=T('都が移った後も', '興福寺や東大寺が残った')),
 PH('woodblock', text=T('経典を写す仕事も', '版木で摺る仕事も続いた')),
 PH('kofukuji2', text=T('興福寺は寺で使うものの', '生産を一手に担ったとも')),
 CARD('墨の注文主が、', '町のすぐそばにいた。', gold=1),
 CL('lab2', start=20, text=T('膠の変化を調べた研究は', '昔からある')),
 CARD('同じ墨を何十年も測り続けた例は', '限られている'),
 CARD('人の一生より長い実験は、', 'そう簡単にはできない。'),
 CL('craft2', text=T('だからこそ手がかりは', '職人の経験と言い伝え')),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、誠実に言えることの', '全てである。'),
 # 09 奈良に残った火 (262-315)
 CH('09', '奈良に残った火', '今も続く墨づくり'),
 PH('nara_street2', text=T('今も奈良市の町なかに', '墨を作る家がある')),
 CL('flame2', text=T('秋風が吹くころ', '仕事場に火が入る')),
 lamp(5, ('壁も天井も真っ黒', 1), soot=1),
 lamp(3, '小さな炎の前に座って、火を守る', soot=.7),
 CL('knead2', text=T('手と足で何度も', '踏み込み、こね返す')),
 CARD('手のひらも爪の先も', '黒く染まる'),
 CARD('奈良の墨づくりは、', '厳しい時代もくぐり抜けてきた。'),
 PH('pen', text=T('万年筆やボールペン', '学校では、磨らずに使える墨汁')),
 CARD('固形の墨を磨る人は、', 'ずっと少なくなった。'),
 CARD('墨を作る家の数も、', 'かつてより大きく減った。'),
 CL('flame3', start=18, text=T(None, 'それでも、火は消えていない')),
 PH('snow2', text=T(None, '冬の朝、まだ暗いうちに')),
 PH('glue4', text=T('冷えきった部屋で', '膠を温め直す')),
 season(center='部屋を暖めすぎない', center2='膠のために'),
 CARD('寒さに耐えることが、', 'そのまま良い墨の条件。', gold=1),
 PH('ink_cake6', text=T('奈良墨', '国の伝統的工芸品')),
 CL('knead3', start=14, text=T('小さな墨を自分の手で握り', '型に入れる')),
 CARD('訪れた人は', '煤と膠の手ざわりを初めて知る'),
 steps(),
 ntl_hi(E1400, ENOW),
 CL('flame4', text=T('奈良の冬の仕事場には', '600年前と同じ黒い粉')),
 PH('school', text=T('思い出してみてください', '小学校の習字の時間')),
 grind('硯に水を差し', ('円を描くように磨る', 1), anim=5),
 grind(('ほのかな香り', 1), scent=1, dark=.9),
 CARD('早く書きたいのに', '先生に「まだ足りない」'),
 CARD('今の墨汁の多くは', '膠の代わりに合成の糊'),
 CARD('磨る手間はいらないが', '黒が深まる楽しみもない'),
 PH('school2', text=T(None, 'そんな記憶をお持ちのかたも')),
 grind(('急いではいけない時間', 1), dark=.7),
 grind('力を入れずに', 'ゆっくりと円を描く', dark=.7),
 PH('calli9', text=T('心が静まり', '書く言葉が整っていく')),
 PH('scholar2', text=T('墨を磨ることは', '書の前の支度')),
 PH('ink_cake7', text=T('あのとき手にしていた墨も', 'きっと奈良で生まれた')),
 lamp(1, ('灯明の煤から600年', 1), soot=.8),
 stk(('磨れば磨るほど小さくなる', 1), worn='anim'),
 stk('やがて消えていく', worn=1),
 PH('calli10', text=T(None, '残るのは、紙の上の黒い線だけ')),
 PH('sutra3', text=T('その線は1000年たっても', '消えないかもしれない')),
 CARD('自分は消えて、', '書かれたものを残す。', gold=1),
 CARD('すごいと声高に', '言う必要はない。'),
 PH('ink_cake8', text=T('黙って年月を重ね', '少しずつ深い黒に')),
 PH('calli11', text=T('そんな生き方に', '人が何かを重ねてきた')),
 th4(kicker='あなたはどの説が真実に近いと思うか'),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=0),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=1),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=2),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', '書道を続けてこられたかた、家に古い墨が残っているかた'),
 grind('引き出しに古い墨が眠っていたら', ('一度、硯に当ててみてください', 1), anim=4),
 PH('ink_cake9', text=T(None, '何十年という時間が育てた色')),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('sumi_end', text=T('それではまた', '次の謎でお会いしましょう')),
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
CHK = {20: '01', 57: '02', 91: '03', 135: '04', 161: '05', 188: '06', 213: '07', 236: '08', 262: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'sumi'}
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
       'title': '奈良墨　古いほど良くなる黒の謎', 'title_en': 'Nara Sumi: Why Old Ink Is Better', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする墨や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '墨・硯・煤の粒・膠の鎖・灯火・松の小屋・インクの色の図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
