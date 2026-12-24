#!/usr/bin/env python3
"""Scene assignment for しめ縄はなぜ逆にねじるのか (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (shime is this film's addition: straw rope of two strands (右縄 / 左縄), rubbing palms, the shapes of shimenawa, shide, a rope across a gateway,
Izumo's great rope to scale, a 1.5 ha field, green vs ripe rice, stripping leaves, bundles twisted into one rope, a cord rolled over clay, the rock cave, two snakes,
kagami-mochi, a Korean doorway rope, east/west New Year decorations, which end comes first, everyday right / sacred left — all schematics without figures;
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

def PH(role, z0=1.0, z1=.86, **kw):
    if 'caption' in kw: kw['text'] = dict(kw['text'], caption=kw.pop('caption'))
    return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def MP(view, kicker=None, pins=(), caption=None, **kw):
    pl = []
    for p in pins:
        p = dict(p); hi = p.pop('hi', None); pl.append(dict(p, col='gold') if hi else p)
    return MAP(view, places=pl, note=(kicker or '') + ('　' + caption if caption else ''), **kw)
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}

def SH(mode, kicker=None, **kw): return {'layout': 'shime', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def rp(d='both', *l, k='縄のねじれ（模式図）', **kw): return SH('rope', k, dir=d, labels=one(l), **kw)
def rub(w='both', *l, **kw): return SH('rub', '手のひらの動き（模式図）', which=w, labels=one(l), **kw)
def shapes(*l, **kw): return SH('shapes', 'しめ縄の形（模式図）', labels=one(l), **kw)
def shide(*l, **kw): return SH('shide', 'しで（模式図）', labels=one(l), **kw)
def bound(*l, **kw): return SH('bound', '縄が分けるもの（模式図）', labels=one(l), **kw)
def giant(*l, **kw): return SH('giant', '出雲大社 神楽殿の大しめ縄（模式図）', labels=one(l), **kw)
def field(*l, **kw): return SH('field', '大しめ縄1本に使う田（模式図）', labels=one(l), **kw)
def rice(*l, **kw): return SH('rice', '刈り取る時期（模式図）', labels=one(l), **kw)
def strip_(*l, **kw): return SH('pick', '藁を選ぶ（模式図）', labels=one(l), **kw)
def bundle(*l, **kw): return SH('bundle', '大しめ縄をなう（模式図）', labels=one(l), **kw)
def jomon(*l, **kw): return SH('jomon', '縄文の模様（模式図）', labels=one(l), **kw)
def iwato(*l, **kw): return SH('iwato', '岩戸の縄（模式図）', labels=one(l), **kw)
def snakes(*l, **kw): return SH('snakes', '絡み合う2匹の蛇？（模式図）', labels=one(l), **kw)
def mochi(*l, **kw): return SH('mochi', '鏡餅と蛇（模式図）', labels=one(l), **kw)
def door(w='none', *l, **kw): return SH('door', '戸口の縄（模式図）', which=w, labels=one(l), **kw)
def kazari(*l, **kw): return SH('kazari', '正月飾りの東と西（模式図）', labels=one(l), **kw)
def izumo(*l, **kw): return SH('izumo', 'しめ縄を張る向き（模式図）', labels=one(l), **kw)
def lr(*l, **kw): return SH('lr', '右と左（模式図）', labels=one(l), **kw)

TH4 = [{'k': '説 1', 'name': '左は\n神聖な向き'}, {'k': '説 2', 'name': '岩戸の縄'}, {'k': '説 3', 'name': '絡み合う\n蛇'}, {'k': '説 4', 'name': '海の向こうの\n左縄'}]
def th4(kicker='しめ縄が逆にねじられる理由', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def WK(n, name, *lines): return CARD(*lines, kicker=f'説 {n} · {name}')
STEPS = [{'label': '田植え', 'sub': '背の高い稲', 'col': '#9DB36A'}, {'label': '青刈り', 'sub': '実が入る前', 'col': '#6F8A44'}, {'label': '乾かす', 'sub': '青みを残す', 'col': '#B9CC84'},
         {'label': '藁を\n選ぶ', 'sub': '冬の間', 'col': '#D9C27E'}, {'label': 'より\n合わせる', 'sub': '大勢で', 'col': '#E8C25A'}]
def steps(hi=None, **kw): return AZ('chain', '大しめ縄ができるまで', steps=STEPS, hi=hi, dt=.25, **kw)
ROOT = [{'label': '境の\nしるし', 'sub': '日常と分ける', 'col': '#8A6A48'}, {'label': '逆に\nねじる', 'sub': 'いちばん簡単な違い', 'col': '#E8C25A'}, {'label': '蛇の\n命', 'sub': '意味が重なる', 'col': '#9DB36A'},
        {'label': '神話の\n光', 'sub': '意味が重なる', 'col': '#F0DFA6'}]
def roots(hi=None, **kw): return AZ('chain', 'どれか1つではないのかも', steps=ROOT, hi=hi, dt=.3, **kw)
EOLD = ev(-10000, '最古の縄', '鳥浜貝塚・1万年以上前', 1); E6000 = ev(-4000, '縄180点以上', 'およそ6000年前', -1); EPYR = ev(-2600, 'ピラミッド', '紀元前26世紀ごろ', 1)
EKOJ = ev(712, '古事記', 'しりくめ縄', 1); EMAN = ev(759, '万葉集', '奈良時代', -1)
DEEP = [EOLD, E6000, EPYR, EKOJ, EMAN]
def dtl(*which, note=None): return TL('縄の歩み', [-11000, 2000], 1000, [hi_(e) if e in which else e for e in DEEP], fmt='bc', note=note)
E30 = ev(1958, '飯南町が納め始める', '昭和30年代', 1); E56 = ev(1981, '神楽殿が新しくなる', '昭和56年', -1); E26 = ev(2026, '8年ぶりのかけ替え', '2026年夏', 1)
NEW = [E30, E56, E26]
def ntl(*which): return TL('出雲大社の大しめ縄', [1950, 2030], 10, [hi_(e) if e in which else e for e in NEW])
JPV = {'c': [35.2, 134.0], 'w': 12}
ASIAV = {'c': [25.0, 115.0], 'w': 60}
IZUMO = [35.402, 132.685]; IINAN = [35.03, 132.71]; TORI = [35.56, 135.88]; ISE = [34.46, 136.72]; KOREA = [36.3, 127.8]; SEA = [19.5, 100.5]
S = [
 # はじめに (1-22)
 PH('hero', text=T('しめ縄は、なぜふつうの縄と', '逆にねじられているのか')),
 PH('nyear', text=T('正月が近づくと', '玄関に藁の飾り')),
 PH('torii', text=T('鳥居や拝殿にも', '太い縄')),
 CL('shrine', text=T('あまりに見慣れた姿', '立ち止まる人は少ない')),
 rp('left', ('その縄のねじれをよく見ると', 1)),
 rp('right', '荷物を縛る縄も、草履を編む縄も', hi='right'),
 rp('both', ('しめ縄は左へねじるのが基本', 1), hi='left'),
 rp('both', '同じ藁、同じ手、向きだけが逆'),
 PH('izumo', text=T('島根県 出雲大社', '日本最大級のしめ縄')),
 giant(weight=1),
 giant(('大人の胴よりはるかに太い', 1), scale=1),
 ntl(E26),
 PH('bale', text=T('荷物を縛るための', '縄ではない')),
 PH('house_door', text=T(None, '戸を閉ざすこともできない')),
 CL('rice_field', text=T('広い田を使い、大勢で力を合わせて', 'ただの藁をここまでの姿に')),
 CL('rope_work', text=T('縄は、物を縛るための', '道具だったはず')),
 CARD('それがいつから、', '何も縛らない縄になったのか。'),
 rp('both', ('なぜ逆にねじらなければならなかったのか', 1)),
 PH('hero2', text=T('今回は', 'しめ縄のねじれに隠された謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 何も縛らない縄 (23-62)
 CH('01', '何も縛らない縄', 'しめ縄とは何か'),
 PH('torii2', text=T('まず', 'しめ縄とは何か')),
 bound(),
 PH('sacred_tree', text=T('鳥居や拝殿', '大きな古い木や岩にも')),
 PH('nyear2', text=T('正月には家の入口に', '悪い気が入らないように')),
 bound('壁でもなければ、柵でもない'),
 bound('くぐろうと思えば、誰でもくぐれる'),
 bound(('縄が1本あるだけで、人は足を止める', 1), stop=1),
 shapes(),
 shapes(hi=0),
 shapes(hi=1),
 shapes(hi=2),
 shide(),
 shide(bolt=1),
 CARD('しめ ＝ 占める', 'という意味から来ているとされる'),
 bound(('ここから先は特別な場所というしるし', 1)),
 PH('straw', text=T('材料は', 'おもに稲の藁')),
 rice(hi='ripe'),
 rice(('穂が実る前に刈り取った青い稲', 1)),
 CL('rice_field2', text=T('米を取ることをあきらめ', '縄のためだけに稲を育てる')),
 CL('rope_hands', text=T('縄を作ること', '「なう」')),
 rp('left', '藁の束を2つに分け、ねじりながら巻きつける', make=1),
 rp('left', ('元に戻ろうとする力が互いを締めつける', 1), force=1),
 rp('left', '糊も釘もないのに、ほどけない'),
 rub('right', '右利きの人には力の入りやすい向きがある'),
 rub('right', '日常の縄はその自然な向きに'),
 rp('right', ('右縄', 1), hi='right'),
 rp('both', ('しめ縄は、その反対の左縄', 1), hi='left'),
 rub('both', ('慣れた手の動きを裏返す', 1), hi='left'),
 PH('wakazari', text=T('1人で小さな輪飾りなら', 'それほどの苦労はない')),
 CL('rope_long', start=20, text=T('何十メートルもの縄となれば', '話は別')),
 rub('left', '一つ一つの動きを確かめながら', hi='left'),
 PH('year_end', text=T('急いでいる年の暮れにも', '手間を省かなかった')),
 CARD('うっかり間違えた', 'わけではないだろう。'),
 PH('shrine_many', text=T('全国の多くの土地で', '逆の向きが守られてきた')),
 MP(ASIAV, '縄に意味を持たせる文化', pins=[PL(KOREA, '朝鮮半島', 1), PL(SEA, '東南アジア', -1), PL(IZUMO, '日本', 1, hi=1)]),
 PH('korea', text=T('朝鮮半島　赤ん坊が生まれた家の', '戸口に張る縄')),
 PH('sea_village', text=T('東南アジアの一帯にも', '境を示すよく似たしるし')),
 CARD('海の向こうにも、', '何も縛らない縄があった。'),
 CARD('日本の人々は、いつから', '縄とともに生きてきたのか。'),
 # 02 1万年前の縄 (63-89)
 CH('02', '1万年前の縄', '鳥浜貝塚'),
 dtl(note='縄の歴史は、文字の歴史よりもはるかに古い'),
 MP(JPV, '福井県 若狭', pins=[PL(TORI, '鳥浜貝塚', 1, hi=1)]),
 PH('jomon_site', text=T('湖に近い湿った土から', '腐るはずの植物の道具')),
 dtl(EOLD),
 CARD('日本で最も古い縄', 'と紹介されている'),
 dtl(E6000),
 dtl(EOLD, EPYR),
 CL('fields_old', text=T('日本列島には', 'まだ米作りも伝わっていない')),
 CL('rope_hands2', start=12, text=T('草や木の皮の繊維を集め', '手でより合わせて縄に')),
 CARD('細い草も、1本なら', '指でちぎれる。'),
 rp('left', ('束ねてねじれば、人の体を支えるほど強くなる', 1), make=1),
 PH('jomon_pot', text=T('火や石器と並ぶほど', '暮らしを変えた発見か')),
 jomon(roll=1),
 PH('net', text=T('石を柄に縛り、網になり', '船をつないだ')),
 PH('jomon_pot2', text=T('そして', '土器の肌を飾る模様にも')),
 jomon(('暮らしの道具であり、飾りでもあった', 1)),
 CL('rice_plant', text=T('やがて稲作が広まり', '藁が手に入るように')),
 CL('rice_harvest', text=T('縄の材料は', '毎年の田から生まれるように')),
 PH('kojiki', text=T('しめ縄が文字の記録に', '現れるのはずっとあと')),
 dtl(EKOJ),
 PH('straw_ends', text=T('しりくめ縄', '藁の端を垂らしたままの縄')),
 PH('manyo', text=T('奈良時代の歌を集めた', '万葉集にも「しめ縄」')),
 dtl(EKOJ, EMAN, note='1300年ほど前には、すでに特別な縄があった'),
 rp('both', ('どちらにねじられていたかは書かれていない', 1)),
 dtl(EOLD, EKOJ, note='どこかで、ある縄だけが日常から切り離された'),
 CARD('その境目は、', 'まだ見えていない。'),
 # 03 青い稲から縄へ (90-126)
 CH('03', '青い稲から縄へ', '飯南町の大しめ縄'),
 PH('izumo2', text=T('大きなしめ縄は', 'どう作られるのか')),
 MP(JPV, '島根県', pins=[PL(IINAN, '飯南町', -1, hi=1), PL(IZUMO, '出雲大社', 1)]),
 PH('snow_village', text=T('中国山地の中', '冬には雪が深く積もる')),
 PH('winter_straw', text=T('農作業のできない季節', '家の中で藁の仕事')),
 ntl(E30),
 ntl(E56),
 steps(hi=0),
 CL('rice_plant2', text=T('背の高くなる品種', '専用の田で育てる')),
 field(),
 field(('野球のグラウンド1面にも匹敵', 1), ball=1),
 rice(timing='just'),
 rice('穂が重くなれば、茎が曲がる', hi='ripe'),
 rice(timing='all'),
 CL('rice_dry', text=T('刈った稲はすぐに乾かし', '青みを残したまましまう')),
 steps(hi=3),
 strip_(),
 strip_('傷んだ藁や色の悪い藁も外す', bad=1),
 PH('winter_work', text=T('冬の間', '来る日も来る日も藁を選ぶ')),
 strip_(('手を抜けば、縄の肌に必ず現れる', 1), bad=1),
 PH('izumo3', text=T('遠くから眺める人には', '藁の1本など見分けられない')),
 PH('straw_hands', text=T('それでも作る人は', 'その1本を選び続ける')),
 PH('mushiro', text=T('芯を作り、むしろで巻いて', '太い束に')),
 bundle(),
 bundle('2本用意し、最後に互いにより合わせる'),
 bundle(crew=1),
 CL('lift', text=T('重い束を持ち上げ', 'ねじり、巻きつける')),
 CL('pull', text=T('どこかで力が緩めば', '縄の形は崩れる')),
 CL('pull2', start=20, text=T('かけ声に合わせ', '全員が同じ瞬間に動く')),
 bundle(twist=1),
 PH('izumo4', text=T('寸法を細かく測らず', '職人の目で見極める')),
 rp('left', 'ねじりが甘ければ、形が緩む'),
 rp('left', '強すぎれば、丸みが失われる'),
 PH('izumo5', text=T('最後は', '人の目と手に委ねられている')),
 steps(hi=4),
 CARD('それだけの手間をかけて、', '何も縛らない縄を作る。'),
 CARD('その理由を、昔の人は', 'どう考えていたのだろうか。'),
 # 04 藁の中に残るもの (127-162)
 CH('04', '藁の中に残るもの', 'ねじれの向きと第1の説'),
 CL('lab', text=T('縄の謎には', '現代の研究も向き合ってきた')),
 PH('jomon_obj', text=T('土の中の縄は', 'ねじれの向きが目でわかる')),
 rp('both', ('鳥浜貝塚の縄には、右も左も', 1)),
 CL('lab2', start=25, text=T('炭素を測り', '年代を調べ直す研究も')),
 CARD('ここから、', '1つのことが見えてくる。'),
 rp('left', ('左にねじる技は、特別な縄のために生まれたのではないらしい', 1)),
 rp('both', '大昔の人は、どちらの向きにもなえた'),
 rp('both', ('それが、いつからか2つに分かれた', 1)),
 rp('right', ('日常の縄は右へ', 1), hi='right'),
 rp('both', ('神聖な縄は左へ', 1), hi='left'),
 CARD('技の問題ではなく、', '意味の問題として。'),
 CARD('大昔の左縄に特別な意味が', 'あったかどうかは、わかっていない'),
 rub('both', '利き手や、受け継いだ手の癖だったとも'),
 rp('both', '古い縄が教えてくれるのは、ねじれの向きまで'),
 PH('old_book', text=T('なぜその向きにしたのかは', '縄の外の手がかりから')),
 th4(),
 th4(hi=0),
 lr(hi='right'),
 lr('日常の動きの多くは、右を中心に', hi='right'),
 lr(hi='left'),
 lr(('日常と逆のことをして、特別な場を示す', 1)),
 PH('shrine_rite', text=T('神を祭る場に', '左を重んじる例が多い')),
 rp('left', ('左にねじるしめ縄も、その代表', 1)),
 PH('purify', text=T('逆にねじった縄には', '悪いものを払う力？')),
 PH('farmhouse', text=T('年の暮れの', '農家を思い描いてみよう')),
 PH('irori', text=T('囲炉裏のそばで', '父親が藁をなっている')),
 rub('both', ('父親は首を振り、手をそっと逆に動かした', 1), hi='left'),
 rub('left', ('正月の縄だけは、こちらに回す', 1), hi='left'),
 PH('irori2', text=T('じいさんも', 'こうしていた')),
 WK(1, '左は神聖な向き', 'だが、この説にも', '弱点がある。'),
 WK(1, '左は神聖な向き', '左が神聖だったから', '左にねじったのか。'),
 WK(1, '左は神聖な向き', '逆にねじる縄があったから', '左が特別に見えてきたのか。'),
 WK(1, '左は神聖な向き', 'どちらが先かは、', 'はっきりしない。'),
 izumo('神様に向かって右を上の位とする決まりもある', hi='most'),
 CARD('左ならいつでも尊いというほど、', '話は単純ではない。'),
 # 05 岩戸の縄 (163-190)
 CH('05', '岩戸の縄', '第2の説'),
 th4(hi=1),
 PH('kojiki2', text=T('古事記に出てくる', '岩戸の縄が元になった？')),
 PH('iwato', text=T('天照大御神が', '岩の洞に隠れてしまう')),
 PH('iwato2', text=T('闇の中、神々は', '洞の前で舞い踊った')),
 PH('iwato3', text=T('のぞいた天照大御神を', '力の強い神が引き出した')),
 iwato(light=1, rope=1),
 iwato(('もうこの内側には戻らないでください', 1), ropeOn=1),
 iwato(ropeOn=1),
 iwato(('二度と世界が闇に戻らないように引かれた線', 1), ropeOn=1),
 iwato('縄は岩の扉よりも強い力を持つ', ropeOn=1),
 CARD('力ずくで閉じ込めるのでも、', '重い石を積むのでもない。'),
 bound(('細い縄1本で、神でさえ越えられない境に', 1)),
 PH('torii3', text=T('鳥居に張られた縄の', '見え方も変わってくる')),
 CL('dawn', text=T('正月の', '夜明け前')),
 PH('shrine_winter', text=T('冷えきった境内で', '白い息を吐いて立つ人々')),
 CL('dawn2', text=T('東の空が明るみ', '太い縄の輪郭が浮かぶ')),
 iwato('最初の光が藁の端に触れる', light=1, ropeOn=1),
 CARD('「明けたね」'),
 PH('iwato4', text=T('光を取り戻した', '神々の姿を重ねたのか')),
 PH('nyear3', text=T(None, '新しい年の光を迎える縄')),
 PH('nyear4', text=T('正月にしめ縄を張る習わしと', 'よく響き合う')),
 WK(2, '岩戸の縄', 'だが、この説にも', '弱点がある。'),
 rp('both', ('古事記には、ねじった向きが書かれていない', 1)),
 WK(2, '岩戸の縄', '張った理由は語られても、', '逆にねじった理由には触れない。'),
 WK(2, '岩戸の縄', '物語が先にあって', '縄が張られるようになったのか。'),
 WK(2, '岩戸の縄', 'すでにあった縄の習わしを、', '物語が取り込んだのか。'),
 WK(2, '岩戸の縄', 'その順番も、', '確かめることはできない。'),
 # 06 絡み合う蛇 (191-216)
 CH('06', '絡み合う蛇', '第3の説'),
 th4(hi=2),
 snakes(),
 PH('snake', text=T('民俗学者 吉野裕子', '蛇への信仰の現れと考えた')),
 PH('snake2', text=T('蛇は古い皮を脱ぎ', '新しい姿になる')),
 CL('life', start=20, text=T('命が何度でも', 'よみがえる力')),
 mochi(),
 CL('paddy', start=20, text=T('ねずみを捕り、水辺に現れる', '稲を作る人々の身近な生き物')),
 snakes('2本の太い束が互いに巻きつき、1本に'),
 snakes(scales=1),
 PH('izumo6', text=T('見上げると', '大きな生き物のうねりのよう')),
 CL('rice_field3', start=25, text=T(None, '藁と稲作の結びつきも深い')),
 PH('raijin', text=T('雷が落ちた田を青竹で囲み', 'しめ縄を張って豊作を願う')),
 CL('storm', start=12, text=T('雨を連れてくる雷に', '稲の実りを重ねた')),
 CL('rice_field4', start=12, text=T('藁の縄は', 'その田から生まれた物')),
 CL('rain', start=16, text=T('夏の夕立が', '過ぎた田')),
 CL('aze', start=35, text=T('あぜ道を', '1匹の蛇が横切っていく')),
 PH('farmer', text=T('田を見に来た老人は', '蛇が消えるまで動かなかった')),
 CARD('追い払うことも、', '声を上げることもない。'),
 PH('farmer2', text=T('老人は静かに', '頭を下げて家へ戻った')),
 WK(3, '絡み合う蛇', 'だが、この説にも', '弱点がある。'),
 WK(3, '絡み合う蛇', '蛇を写したと書き残した', '古い記録は見つかっていない。'),
 WK(3, '絡み合う蛇', '形が似ていることと、', 'それを写したことは別の話。'),
 WK(3, '絡み合う蛇', '論の運びに強引な所がある', 'という声もある。'),
 rp('both', ('2匹の蛇なら、右にねじっても形は変わらない', 1)),
 CARD('左でなければならない理由は、', 'ここからは見えてこない。'),
 # 07 海の向こうの左縄 (217-245)
 CH('07', '海の向こうの左縄', '第4の説'),
 th4(hi=3),
 MP(ASIAV, 'アジアの広い地域で', pins=[PL(KOREA, '朝鮮半島', 1, hi=1), PL(SEA, '東南アジア', -1), PL(IZUMO, '日本', 1)]),
 PH('korea2', text=T('朝鮮半島の中部から南', '赤ん坊が生まれると戸口に縄')),
 door('none', ('「左縄」という名でも呼ばれてきた', 1)),
 rp('left', 'ふつうの縄とは逆に、左へねじる', hi='left'),
 door('none', '生まれてから3週目ごろまで'),
 door('both'),
 PH('korea3', text=T('縄は、外から来る人に', '語りかけていた')),
 door('girl', ('今、この家には守るべき小さな命がある', 1)),
 door('girl', ('しばらくは入らないでください', 1)),
 PH('korea4', text=T('壁も鍵もなく', '1本の縄が静かに伝えた')),
 PH('sea_village2', text=T('東南アジアの山の村にも', 'しめ縄を思わせる習わし')),
 PH('sea_village3', text=T('言葉の違う人々が', '縄や草で特別な場所を示す')),
 MP(ASIAV, '1本の長い縄を渡したように', pins=[PL(KOREA, '朝鮮半島', 1, hi=1), PL(SEA, '東南アジア', -1, hi=1), PL(IZUMO, '日本', 1, hi=1)]),
 PH('korea_winter', text=T('寒い朝の', '村を思い描いてみたい')),
 PH('korea5', text=T('荷を抱えた男が', '知り合いの家の前で')),
 door('girl', '戸口に、昨日まではなかった縄'),
 door('girl', ('挟まれた松葉を見て、荷を軒下にそっと置いた', 1)),
 CL('korea_village', text=T('声をかけずに帰る背中が', '朝もやの中へ')),
 CL('rice_field5', start=22, text=T('米を作り', '藁を使う暮らし')),
 rp('both', ('大切な場所を囲み、ねじれを日常と逆にする心', 1), hi='left'),
 MP(ASIAV, '海を挟んだ2つの土地', pins=[PL(KOREA, '朝鮮半島', 1, hi=1), PL(IZUMO, '日本', 1, hi=1)]),
 CL('rice_plant3', start=10, text=T('稲作とともに広まった', '古い習わし？')),
 WK(4, '海の向こうの左縄', 'だが、この説にも', '弱点がある。'),
 WK(4, '海の向こうの左縄', '似た習わしがあっても、', '同じ所から始まったとは限らない。'),
 WK(4, '海の向こうの左縄', 'どちらかから伝わったのか、', '別々に生まれたのか。'),
 WK(4, '海の向こうの左縄', '決め手になる古い縄や記録は', '乏しい。'),
 rp('left', ('最初の1本がなぜ逆にねじられたのかは、残されたまま', 1)),
 # 08 決着はついていない (246-258)
 CH('08', '決着はついていない', '4つの説を並べて'),
 th4(note='どれにもうなずける根拠があり、どれも決め手を欠く'),
 th4(hi=0), th4(hi=1), th4(hi=2), th4(hi=3),
 roots(),
 roots(hi=0),
 roots(hi=1),
 roots(hi=[2, 3]),
 PH('old_rope', text=T('初めて逆にねじった人は', '理由を書き残していない')),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、誠実に言えることの', '全てである。'),
 # 09 雪の町の藁仕事 (259-313)
 CH('09', '雪の町の藁仕事', '今も続く縄づくり'),
 PH('izumo7', text=T('出雲大社のしめ縄には', 'もう1つの逆')),
 izumo(hi='most'),
 izumo(hi='izumo'),
 izumo(('左を上の位とする古くからの習わし', 1), hi='izumo'),
 izumo('ねじる向きではなく、張るときの左右の話'),
 PH('shrine_many2', text=T('同じしめ縄でも', '土地ごとに守ってきた形')),
 kazari(),
 kazari('東は輪に、西は横に長く'),
 CARD('外す日は', '1月7日の所も、15日まで残す所も'),
 PH('ise', text=T('伊勢志摩', '1年を通して玄関に')),
 PH('izumo8', text=T('その大しめ縄を飯南町の人々は', '今も作り続けている')),
 PH('villagers', text=T('初めは', '信者や地元の住民が中心')),
 CL('crowd_work', start=10, text=T('老人クラブの人々から', '職人たちの組合へ')),
 PH('izumo9', text=T('見学できる施設もあり', '全国の神社から注文が届く')),
 CARD('海の向こうからの', '依頼もあるという。'),
 CARD('道のりが', '易しいわけではない。'),
 CL('rice_harvest2', start=22, text=T('背の高い稲を育てる田も', '藁をなえる手も少なくなった')),
 CL('combine', text=T('今の稲刈りでは', '藁を細かく刻んで田に戻す')),
 PH('thatch', text=T('かつては屋根にも', 'むしろにも、米俵にも藁')),
 PH('bale2', text=T('長い藁そのものが', '手に入りにくい品に')),
 PH('market', text=T('家の正月飾りも', '店で買うものに')),
 ntl(E26),
 CL('truck', start=15, text=T('飯南町で仕上げた縄が', '山を下りて出雲へ')),
 CL('crane', text=T('クレーンでつり上げられ', '古い縄のあった場所に')),
 PH('izumo10', text=T('青い稲の色を残した', '藁の香り')),
 CARD('数年の後には、', 'また次の縄がなわれる。'),
 CARD('今は、同じ物を', '長くもたせる時代。'),
 CARD('だが、', 'しめ縄は違う。'),
 PH('old_rope2', text=T('藁は雨と風にさらされ', 'やがて傷んでいく')),
 PH('shrine_new', text=T('傷むからこそ', '作り替える日が必ず来る')),
 CL('crowd_work2', text=T('そのたびに人が集まり', '手の動きが次の世代へ')),
 PH('year_end2', text=T('昔の家では、年の暮れに', '誰かが藁をなっていた')),
 PH('doma', text=T(None, '土間に広がる乾いた藁の匂い')),
 rub('left', ('手のひらをこすり合わせる音', 1), hi='left'),
 kazari('だいだいやうらじろを付けて玄関に', hi='east'),
 PH('nyear5', text=T('いつもの家が', '少しだけ改まって見えた')),
 rp('both', '向きが逆であることを、誰も口にしなかった', hi='left'),
 PH('nyear6', text=T('すごいと声高に', '言う必要もなかった')),
 CL('rope_hands3', start=16, text=T('正月の縄はこう作るもの', '手から手へ')),
 rp('left', ('わけは忘れられても、向きだけは残った', 1), hi='left'),
 CARD('理由を知らないまま守ることを、', 'いい加減だと笑うこともできる。'),
 PH('shrine_end', text=T('わけのわからないものを捨てずに', '渡してきた人々がいた')),
 th4('あなたはどの説が真実に近いと思いますか'),
 th4(hi=0), th4(hi=1), th4(hi=2), th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', 'しめ縄をなっていたかた、土地ごとの正月飾りをご存じのかた'),
 PH('torii4', text=T('この正月、しめ縄を見かけたら', 'ねじれを目で追ってみてください')),
 rp('left', ('ふだんの縄と反対の向きに、藁が巻き上がっている', 1), hi='left'),
 PH('end', text=T('名も知らない誰かが', '手の動きを裏返したしるし')),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('end2', text=T(None, '次の謎でお会いしましょう')),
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
CHK = {23: '01', 63: '02', 90: '03', 127: '04', 163: '05', 191: '06', 217: '07', 246: '08', 259: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'shime'}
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
       'title': 'しめ縄はなぜ逆にねじるのか', 'title_en': 'Shimenawa: Why the Left Twist?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする縄や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '縄のねじれ・しめ縄の形・大しめ縄・稲・戸口の縄などの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
