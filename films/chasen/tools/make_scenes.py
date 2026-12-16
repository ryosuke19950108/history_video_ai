#!/usr/bin/env python3
"""Scene assignment for 高山茶筌の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; no joins), in order → scenes.json.
Layouts: index.html `L.*` (chasen is this film's addition: the whisk in side view and from above, whisking in a bowl, the making stages, the culm in section,
tree vs bamboo, one thick rod vs many thin strips, the node that stops a split, bamboo drying on a winter field — all schematics without figures;
aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only (The Met, the Art Institute of Chicago, Cleveland, Wikimedia Commons, Internet Archive) and GSI aerials; photos are chosen by role (R below).
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('takaair', 'takawide', 'kinki', 'kansai')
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

LX = 1250
def CS(mode, kicker=None, **kw): return {'layout': 'chasen', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def lbs(*a, x=LX, y=420, s=40, gap=64, al='left'):
    out = []
    for i, v in enumerate(a):
        t, h = (v, 0) if isinstance(v, str) else v
        out.append(LB(t, x, y + i * gap, s=s, hi=h, al=al))
    return out
def _L(l, kw, x=LX, y=420, s=40, al='left'):
    if 'labels' in kw: return kw.pop('labels')
    return lbs(*l, x=kw.pop('lx', x), y=kw.pop('ly', y), s=kw.pop('ls', s), al=al)
def one(l, y=890, s=38):   # all labels on one line at the bottom (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def wk(*l, k='茶筌（模式図）', **kw): return CS('whisk', k, labels=_L(l, kw), **kw)
def top(*l, k='茶筌を上から見る（模式図）', **kw): return CS('top', k, labels=_L(l, kw), **kw)
def bowl(*l, k='茶碗の中（模式図）', **kw): return CS('whisking', k, labels=_L(l, kw, 1300, 380, 38), **kw)
def make(st, *l, k='茶筌づくり（模式図）', **kw): return CS('make', k, stage=st, labels=_L(l, kw), **kw)
def fiber(*l, k='竹の切り口（模式図）', **kw): return CS('fiber', k, labels=_L(l, kw, 1180, 380, 38) if not kw.get('zoom') else one(l, 255, 34), **kw)
def grow(*l, k='木と竹の育ち方（模式図）', **kw): return CS('grow', k, labels=one(l, 250, 36), **kw)
def bend(*l, k='曲げてみる（模式図）', **kw): return CS('bend', k, labels=one(l, 250, 34) if l else [], **kw)
def node(*l, k='節のはたらき（模式図）', **kw): return CS('node', k, labels=_L(l, kw), **kw)
def dry(*l, k=None, **kw): return CS('dry', k, labels=one(l, 920, 40), **kw)
TY = dict(n16={'n': 16, 'label': '16本', 'sub': '荒穂'}, n80={'n': 80, 'label': '80本', 'sub': '常穂'}, n100={'n': 100, 'label': '100本'}, n120={'n': 120, 'label': '120本', 'sub': '数穂'})
def types(keys, hi=None, k='穂の数（模式図）', **kw): return CS('types', k, items=[dict(TY[q], hi=(hi == i)) for i, q in enumerate(keys)], labels=kw.pop('labels', []), **kw)
COLS = [{'n': 64, 'col': 'white', 'label': '白竹'}, {'n': 64, 'col': 'black', 'label': '黒竹'}, {'n': 64, 'col': 'smoked', 'label': '煤竹', 'sub': 'いろりの煙'}]
def colors(hi=None, k='流派で変わる竹の色（模式図）', **kw): return CS('types', k, items=[dict(c, hi=(hi == i)) for i, c in enumerate(COLS)], **kw)
STEPS = [{'label': '竹を\n伐る', 'col': '#7E9A4E'}, {'label': '干して\n寝かせる', 'col': '#E4D8B6'}, {'label': '割る', 'col': '#C9B27A'}, {'label': '味削り', 'col': '#B98A50'}, {'label': '糸を\nかける', 'col': '#2B2420'}]
def steps(hi=None, **kw): return AZ('chain', '茶筌ができるまで', steps=STEPS, hi=hi, dt=.22, **kw)
FAM = [{'label': '割る', 'sub': '若い者', 'col': '#C9B27A'}, {'label': '味を\n削る', 'sub': '腕の立つ者', 'col': '#B98A50'}, {'label': '糸を\nかける', 'sub': '年寄り', 'col': '#2B2420'}]
def fam(hi=None, **kw): return AZ('chain', '家族で分け合う仕事', steps=FAM, hi=hi, dt=.3, **kw)
TH4 = [{'k': '説 1', 'name': '門外不出の\n掟'}, {'k': '説 2', 'name': '寒い里の\n竹'}, {'k': '説 3', 'name': '茶人の\n注文'}, {'k': '説 4', 'name': '使えば減る\n道具'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def BARS(kicker, items, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': [{'label': a, 'value': b, 'text': c, 'hi': h} for a, b, c, h in items], 'bg': kw.pop('bg', None), **kw}
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E1450 = ev(1450, '高山で茶筌が生まれる', '室町時代中頃（産地の伝え）', 1); E1467 = ev(1467, '応仁の乱', '', -1); E1587 = ev(1587, '北野の大茶会', '高山から200本（伝え）', 1); E1603 = ev(1603, '江戸幕府', '', -1)
def atl(evs, **kw): return TL('茶筌の始まり', [1420, 1620], 20, list(evs), **kw)
M1450 = ev(1450, '茶筌づくりの始まり', '産地の伝え', 1); M1603 = ev(1603, '江戸幕府が開かれる', '', -1); M1868 = ev(1868, '江戸の幕府が閉じる', '', 1)
M1945 = ev(1940, '昭和の戦争の頃', '一子相伝が揺らぐ', -1); M1970 = ev(1970, '50軒ほど', '奈良県の資料', 1); M2023 = ev(2023, '約20軒', '', -1)
def mtl(evs, **kw): return TL('高山の茶筌', [1400, 2040], 100, list(evs), **kw)
TAKA = [34.7445, 135.715]; NARA = [34.685, 135.805]; KYOTO = [35.0116, 135.7681]; SAKAI = [34.5733, 135.4831]; OSAKA = [34.6937, 135.5023]; HANGZHOU = [30.274, 120.155]; JP = [34.7, 135.8]
KANSAI = [34.80, 135.66]
def kansai(text, places=None, routes=None, **kw):
    return P('kansai', KANSAI, (150000, 140000), rings=places or [PL(TAKA, '高山', 1, r=40)], routes=routes, text=text, **kw)
SONG = {'c': [32.5, 127.5], 'w': 22}
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}
def WK(n, name, txt='ここにも足りない所がある。', lead='だが、'): return CARD(lead, txt, kicker=f'説 {n} · {name}')
S = [
 # はじめに (1-21)
 PH('chasen', text=T('たった1本の竹の筒が', 'なぜ折れずにしなるのか')),
 CL('craft', text=T(None, '竹は割れやすい')),
 make(1, '縦に刃を入れれば', ('端まで一気に裂ける', 1), k='竹を割る（模式図）'),
 CARD('「竹を割ったような」', 'という言葉があるほどだ。'),
 wk('髪の毛ほど細く裂き', ('湯の中で何百回も振る', 1), n=120),
 bend('普通なら、すぐに折れてしまうはず', l2='細く裂いた穂', amt=.6),
 bowl(('茶筌は折れない', 1)),
 PH('matcha', text=T('茶碗の中で弾み', '細かな泡を立てていく')),
 CARD('釘も使わず、', '接着剤も使わない。'),
 wk('穂も軸も', ('もとは1本の同じ竹', 1), hi='node'),
 PH('chasen2', text=T('継ぎ足しはない', 'ただ割って削っただけ')),
 CARD('もう1つ、', '不思議なことがある。'),
 kansai(T('茶筌の9割以上が', '奈良県の小さな里から'), places=[PL(TAKA, '高山', 1, r=40, col='gold')]),
 P('takawide', TAKA, (9000, 6500), rings=[PL(TAKA, '生駒市 高山', 1, r=60)], text=T(None, '生駒市の高山')),
 P('takaair', TAKA, (1700, 1200), text=T('500年もの間', 'この里だけが作り続けてきた')),
 PH('takayama', text=T(None, 'なぜ高山だったのか')),
 CARD('なぜ、ほかの土地には', '広がらなかったのか。'),
 PH('chasen3', text=T('今回は', '竹1本に隠された技と里の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 消えていく道具 (22-57)
 CH('01', '消えていく道具', '茶筌とは', B('chasen', None, 1500, .4)),
 wk(('抹茶と湯を混ぜる', 0), ('竹の道具', 1)),
 wk('長さは', ('12センチに満たない', 1), ruler=1),
 PH('chasen2', text=T(None, '手のひらに載る小ささ')),
 types(['n16', 'n80', 'n120'], labels=one(['穂の数は使い道で違う'], 300, 36)),
 bowl('濃い茶には', ('穂の少ないもの', 1), koicha=1),
 bowl('薄い茶には', ('穂の多いもの', 1)),
 types(['n16', 'n80', 'n120'], hi=2, labels=one(['外側の穂の本数で数える'], 300, 36)),
 top('120本立て', ('内側も合わせて', 0), ('200本を超える', 1), n=120, count=1),
 bowl(('振ってみると', 0), ('働きがわかる', 1)),
 bowl('外の穂は', ('茶碗の肌に沿って動く', 1), hi='outer'),
 bowl('内の穂は', ('茶の粉のだまをほぐす', 1), hi='inner', lumps=1),
 top('外と内で', ('役目が違う', 1), n=60, hi='outer'),
 bowl('手首を軽く動かすだけで', ('細かな泡の層', 1)),
 make(0, '親指ほどの太さの竹', ('1本から', 1), k='材料の竹（模式図）'),
 PH('chasen3', text=T('産地の紹介によれば', '100を超える種類がある')),
 colors(labels=one(['流派によって竹の色まで変わる'], 300, 36)),
 colors(hi=2, labels=one(['白い竹、黒みを帯びた竹、いぶされた竹'], 300, 36)),
 PH('chasen4', text=T(None, '同じ道具に、これだけの顔')),
 PH('teabowl', text=T('茶の湯の道具には', '名物と呼ばれるものが多い')),
 PH('chaire', text=T('茶碗や茶入れや釜は', '持ち主の名とともに')),
 CARD('ところが', '茶筌は違う。'),
 wk('使えば穂先は傷み', ('いつかは役目を終える', 1), broken=1),
 CARD('箱に納めて', '後の世に残す道具ではない。'),
 PH('chashaku', text=T('名のある茶人が削った茶杓', '筒に入れて大切に残された')),
 CARD('茶筌には、', 'そうした扱いがほとんどない。'),
 wk('穂先が1本折れただけで', ('もう客の前に出せない', 1), broken=1),
 PH('teaprint', text=T('いちばん働き', 'いちばん早く去っていく')),
 PH('teaphoto', text=T('茶会の場では', '新しい茶筌を使うのが礼儀')),
 wk('清らかな穂先を見せる', ('もてなしの始まり', 1), hi='tips'),
 CARD('消えていくことを', '前提にしている。'),
 PH('teabowl2', text=T('500年前の茶碗は美術館に', '500年前の茶筌にはまず出会えない')),
 PH('matcha', text=T('消えやすい道具が', '海を越えて求められている')),
 PH('matcha2', text=T(None, '抹茶は世界の町で')),
 CARD('パリやロンドンでも、', '高山の茶筌が紹介された。'),
 wk('材料も形も', ('昔とほとんど変わらない', 1)),
 # 02 室町の頼まれごと (58-90)
 CH('02', '室町の頼まれごと', '茶筌の始まり', B('song', None, 1500, .4)),
 MAP(SONG, places=[PL(HANGZHOU, '宋', -1, col='gold'), PL(JP, '日本', 1)], note='茶筌の祖先は中国に'),
 PH('song', text=T('宋の時代', '粉の茶を湯で点てる')),
 PH('songbook', text=T('当時の茶の書物に', '茶筌のような道具')),
 MAP(SONG, places=[PL(HANGZHOU, '宋', -1, col='gold'), PL(JP, '日本', 1)], routes=[RT(JP, HANGZHOU, None, col='gold', dashed=1)], note='海を渡った僧たちも目にした'),
 PH('chinatea', text=T('中国では、やがて', '茶の葉を湯に浸す飲み方へ')),
 CARD('粉の茶を点てる習慣は、', '少しずつ姿を消していく。'),
 CARD('道具もまた、', '使われなくなった。'),
 CARD('途切れずに残り、', '独自に磨かれたのが日本だった。', gold=1),
 wk('日本の遺跡からも', ('竹の先を細かく裂いた道具', 1), open=.75, n=40, k='竹の先を裂いた道具（模式図）'),
 CARD('愛知県の岩倉城の跡から', '2点が出土した。'),
 CARD('研究者は、その多くを', '茶の道具と見ている。'),
 CARD('よく似た楽器や台所の道具もあり、', '見分けには注意が要る。'),
 PH('teaprint2', text=T('茶が根を下ろすと', '飲み方も変わっていった')),
 PH('monk', text=T('眠気を払う僧の茶から', '武士や町の人々の楽しみへ')),
 CARD('産地を当てる遊びが', '流行した時代もあった。'),
 PH('tearoom', text=T('にぎやかな茶から', '静かに心を通わせる茶へ')),
 PH('juko', text=T('その変わり目に', '珠光という人がいた')),
 atl([hi_(E1450)], note='高山の茶筌の始まり（産地の伝え）'),
 P('takawide', TAKA, (5000, 3600), rings=[PL(TAKA, '高山', 1, r=50)], text=T('里を治めた鷹山氏', '次男・宗砌')),
 PH('renga', text=T('宗砌は', '連歌を好む教養の人')),
 PH('juko', text=T('友人に', 'わび茶の祖・村田珠光')),
 CARD('茶を点てるのに', 'ふさわしい道具を。', kicker='珠光の頼み（産地の伝え）'),
 make(1, '工夫を重ね', ('竹を細かく割った', 1)),
 CARD('帝の目にも触れ、', '「高穂」の名を賜った。', kicker='産地の伝え'),
 P('takaair', TAKA, (1600, 1100), text=T('里の名も、やがて', '高山と書くように')),
 CARD('美しい話である。'),
 CARD('産地に伝わる由来で、', '当時の記録では確かめられない。'),
 MAP(SONG, places=[PL(HANGZHOU, '宋', -1, col='gold'), PL(JP, '日本', 1)], note='茶を点てる竹の道具は、それより前から海の向こうに'),
 wk('茶の湯の心にかなう', ('形へ作り変えた', 1)),
 mtl([hi_(M1450)], note='それから500年余り'),
 mtl([M1450, hi_(E1467), M1603, M1868]),
 CL('craft', text=T('冬になると竹を伐り', '穂を削り続けてきた')),
 # 03 手の中で裂く (91-137)
 CH('03', '手の中で裂く', '茶筌ができるまで', B('chasen2', None, 1500, .4)),
 steps(),
 steps(labels=[]),
 CARD('包丁、小刀、竹べら。', '残りは人の指が受け持つ。'),
 CL('craft', text=T(None, '機械の音はほとんどしない')),
 CL('craft2', text=T('竹の裂ける乾いた音', '小刀が繊維をなでる音')),
 CL('bamboo', text=T(None, '仕事は冬に始まる')),
 PH('hachiku', text=T('ハチク', '細くて粘りのある竹')),
 CL('bamboo2', text=T('育って2年から3年', '寒い時期に選んで伐る')),
 CARD('水を吸い上げていない季節の竹は', '虫がつきにくく、長もちする。'),
 dry('湯で煮て油を抜き、田んぼで天日にさらす', white=.15, k='竹干し（模式図）'),
 dry('青かった竹が、冬の日ざしで白く', bleach=1, sun=1, k='竹干し（模式図）'),
 dry('高山の冬の風景', white=.85, k='竹干し（模式図）'),
 CARD('蔵に入れて', 'さらに2年、3年寝かせる。'),
 CARD('すぐに使えば', '後から縮んで狂いが出る。'),
 CARD('寝かせている間にも', '使えなくなる竹が出る。'),
 CARD('割れたもの、曲がったもの、', '染みの浮いたもの。'),
 CARD('何年も待った末に', 'はねられる竹が少なくない。'),
 make(0, '時間とふるいを', ('くぐり抜けた1本', 1), col='white'),
 make(0, ('12センチほどに切る', 1)),
 make(1, '節から先の皮をむき', ('まず16に割る', 1)),
 make(1, '細い竹なら', ('12に割る', 1), n=12),
 make(2, '外側へ折り曲げ', ('内側の柔らかな身を取る', 1), flesh=1),
 make(2, '残すのは', ('皮に近い強い部分', 1), flesh=1),
 make(3, '1片を', ('さらに細かく割る', 1)),
 make(3, '80本立てなら', ('1片を10本に', 1)),
 make(3, '太いものと細いものを', ('交互に', 1), thick=1),
 make(3, ('太い方が外の穂', 1), '細い方が内の穂', thick=1),
 CL('craft2', text=T('浅く切り目を入れ', '後は手で裂いていく')),
 fiber('繊維に沿って裂けば', ('途中で切れない', 1)),
 CARD('割れやすいという弱点が、', '頼もしい味方になる。', gold=1),
 make(4, ('味削り', 1)),
 make(4, '湯に浸して柔らかくし', ('内側を薄く削ぐ', 1)),
 make(4, '根元から先へ', ('行くほど薄く', 1)),
 make(4, '薄すぎると', ('腰が抜ける', 1), bad='thin'),
 make(4, '厚すぎると', ('茶碗を傷める', 1), bad='thick'),
 CARD('茶の味はここで決まる。', '最も難しい仕事。', gold=1),
 make(4, '手元には', ('小さな木の台', 1)),
 make(4, '外へ向けて', ('小刀をすっと走らせる', 1)),
 make(5, '指でしごくと', ('先が内側へ丸まる', 1)),
 CARD('入れすぎれば折れ、', '弱すぎれば腰のない穂に。'),
 top('120本のどれもが', ('同じ厚さ、同じしなり', 1), n=120, count=1),
 make(7, '外の穂の角を', ('1本ずつ落とす', 1)),
 make(7, '茶の泡が', ('つきにくくなる', 1)),
 make(6, '糸をかけて', ('外と内の穂を分ける', 1)),
 wk('1本でも折れれば', ('そこまでの仕事は無駄', 1), broken=1),
 CL('craft', text=T('やり直しのきかない作業を', '毎日くり返してきた')),
 # 04 竹の中の筋 (138-172)
 CH('04', '竹の中の筋', '折れない理由', B('bamboo_p', None, 1500, .4)),
 CL('bamboo2', text=T(None, '竹はなぜ応えられるのか')),
 fiber('秘密は', ('竹の体のつくり', 1)),
 grow('木は年ごとに太り、年輪を重ねる'),
 grow('竹はそうではない'),
 grow('数か月で一気に伸びきる'),
 fiber('丈夫な繊維の束が', ('縦に何本も', 1)),
 fiber('切り口を拡大すると、束は均等に並んでいない', zoom=1),
 fiber(('内側はまばら、皮に近いほど密', 1), zoom=1),
 CARD('鉄筋を外側に集めた', '柱のようなもの。'),
 CL('bamboo', text=T('軽いのに強く', '曲げても元へ戻る')),
 fiber('内側の身を捨て', ('皮に近い所だけ残す', 1), keep=1),
 fiber('繊維が詰まった部分を', ('選び取っている', 1), keep=1),
 fiber('繊維に沿って裂くから', ('1本1本の筋が切れない', 1), keep=1),
 top('120本に分けても', ('穂は小さな竹のまま', 1), n=120),
 bend('細く裂くことには、別の意味もある'),
 bend('太い1本を曲げれば、外側が引っ張られて折れる'),
 bend('細い穂なら、かかる力はずっと小さい'),
 bend('100本を超える穂が力を分け合う'),
 CARD('強くするのではなく、', '細く分かれること。', gold=1),
 make(5, '湯に浸して', ('形を整える', 1)),
 make(5, '温めると柔らかく', ('冷めると形を覚える', 1), cool=1),
 wk('穂先の丸みは', ('熱と指の力が作った', 1), hi='tips'),
 wk('節の使い方にも', ('知恵がある', 1), hi='node'),
 wk('持ち手のすぐ上に', ('節が1つ', 1), hi='node'),
 node('裂け目は', ('節で止まりやすい', 1)),
 node('穂は分かれても', ('根元は1つの筒のまま', 1)),
 CARD('割れる力と、', '割れを止める力。', gold=1),
 wk('竹はその両方を', ('1本の中に備えていた', 1), hi='node'),
 CARD('昔の人が', '顕微鏡をのぞいたわけではない。'),
 CL('craft2', text=T('どこを残し、どこを捨てるか', '手は正しく知っていた')),
 PH('chasen', text=T('よい竹とよい技があれば', '折れない穂は作れる')),
 CL('bamboo2', text=T(None, '竹なら日本中の里に生えている')),
 P('takaair', TAKA, (1700, 1200), text=T(None, 'なぜ高山だけが茶筌の里に')),
 th4(),
 # 05 門外不出の掟 (173-197)
 CH('05', '門外不出の掟', '説 1', B('takaair', TAKA, 1700, .4)),
 th4('説 1', hi=0),
 CARD('宗砌の技は初めのうち', '一族だけの秘伝とされた。'),
 CARD('主だった家臣16人に', '茶筌作りと商いが許された。', kicker='産地の伝え'),
 CARD('技は', '跡継ぎだけに教えた。'),
 CARD('一子相伝', '1人の子にだけ伝える決まり', gold=1),
 CARD('作り方が漏れなければ、', 'よその土地では真似ができない。'),
 CARD('江戸時代には、名字を許された', '茶筌師の家が13あったとも。'),
 CARD('商売敵が現れなければ、', '仕事も値打ちも保たれる。'),
 PH('night', text=T(None, '夜の仕事場を思い浮かべてみたい')),
 wk('戸を閉め切った部屋で', ('灯りに穂先をかざす', 1), hi='tips', bg=None),
 CARD('息子は正面ではなく、', 'すぐ横に座らされる。'),
 CARD('手元を', '同じ向きから見るためだ。'),
 CARD('父は口では', '何も教えない。'),
 make(4, '小刀を動かす速さを', ('少しだけ落とした', 1)),
 make(4, '手首の角度を', ('目に焼きつける', 1)),
 PH('chasen3', text=T('秘伝には', '品質を守るという役目も')),
 CARD('誰でも作れるようになれば、', '粗末な品も出回る。'),
 PH('teaprint', text=T('高山の名を信じて買う', '茶人を裏切らないために')),
 CARD('隠すことは、', '名前に責任を持つことだった。', gold=1),
 WK(1, '門外不出の掟', 'この説には弱点がある。'),
 PH('chasen2', text=T(None, '茶筌は売り物である')),
 wk('買った人は', ('手に取って調べられた', 1)),
 PH('basket', text=T('腕のよい竹細工師なら', '作り方の見当がつく')),
 CARD('秘密だけで', '500年も守れるものだろうか。'),
 # 06 寒い里の竹 (198-223)
 CH('06', '寒い里の竹', '説 2', B('kansai', KANSAI, 150000, .4)),
 th4('説 2', hi=1),
 kansai(T('大阪と奈良の境に近い', '丘の里'), places=[PL(TAKA, '高山', 1, r=40, col='gold'), PL(OSAKA, '大阪', -1, r=30), PL(NARA, '奈良', 1, r=30)]),
 dry('冬は冷え込み、雪は少ない', frost=1, sun=1, white=.5),
 dry('よく晴れて乾いた風が吹く', white=.6),
 dry('竹を天日にさらすには、願ってもない気候', bleach=1, sun=1),
 CARD('雪の深い土地では、', '竹を外に並べておけない。'),
 CARD('暖かすぎる土地では、', '竹が締まらないとも。'),
 kansai(T(None, '都に近いことも大きかった'), places=[PL(TAKA, '高山', 1, r=40, col='gold'), PL(KYOTO, '京都', 1, r=30)]),
 kansai(T('茶の湯が花開いた', '京都と奈良、そして堺'), places=[PL(TAKA, '高山', 1, r=40, col='gold'), PL(KYOTO, '京都', 1, r=30), PL(NARA, '奈良', 1, r=30), PL(SAKAI, '堺', -1, r=30)]),
 kansai(T('3つの町のどこへも', '歩いて行ける場所'), places=[PL(TAKA, '高山', 1, r=40, col='gold'), PL(KYOTO, '京都', 1, r=30), PL(NARA, '奈良', 1, r=30), PL(SAKAI, '堺', -1, r=30)],
        routes=[RT(TAKA, KYOTO, None, col='gold', dashed=1), RT(TAKA, NARA, None, col='gold', dashed=1), RT(TAKA, SAKAI, None, col='gold', dashed=1)]),
 PH('teaprint2', text=T('茶人の注文を聞き', '次の品にすぐ生かす')),
 dry('冬の朝の田を描いてみよう', white=.5, sun=0, frost=1),
 dry('白くなりかけた竹が円く組まれて立つ', white=.6, sun=.3),
 dry('霜が竹を覆い、日が昇るとしずくに', frost=1, drops=1, sun=1, white=.65),
 dry('青みの残る側を日に向ける', white=.7, sun=1),
 CARD('この仕事が終わる頃、', '里に春が来る。'),
 CL('bamboo', text=T('里の周りには', '細いハチクの林')),
 CL('bamboo2', text=T('冬になれば', '裏山に入って伐ればよかった')),
 grow('竹は伐っても数年でまた育つ', l1='木：育つのに何十年', l2='竹：数年でまた育つ'),
 CL('bamboo', text=T('毎年同じ山から', '同じ竹を採り続けられる')),
 WK(2, '寒い里の竹', 'ここにも足りない所がある。', 'もっともらしい話だが、'),
 kansai(T('似たような気候の里なら', '近畿のあちこちにあった'), places=[PL(TAKA, '高山', 1, r=40)]),
 PH('kyotobamboo', text=T(None, '京都の周りにも竹の名所は多い')),
 CARD('なぜ、そこで', '茶筌の里が育たなかったのか。'),
 CARD('気候と地の利だけでは、', '高山でなければならない訳にならない。'),
 # 07 茶人の注文 (224-251)
 CH('07', '茶人の注文', '説 3', B('teaprint', None, 1500, .4)),
 th4('説 3', hi=2),
 PH('rikyu', text=T('村田珠光から千利休へ', '茶の湯は姿を変えていった')),
 colors(labels=one(['流派が分かれると、好みも分かれる'], 300, 36)),
 colors(hi=1, labels=one(['穂の形に、竹の色'], 300, 36)),
 types(['n16', 'n80', 'n120'], labels=one(['糸の色に、穂の数'], 300, 36)),
 PH('chasen4', text=T(None, 'それぞれの家が、それぞれの茶筌を')),
 PH('hideyoshi', text=T('北野の大茶会に', '高山から200本が届けられた（伝え）')),
 CARD('注文が細かくなれば、', '応える腕も上がる。'),
 types(['n80', 'n100', 'n120'], hi=1, labels=one(['80本では足りない、100本に挑む'], 300, 36)),
 types(['n80', 'n100', 'n120'], hi=2, labels=one(['100本ができれば、次は120本'], 300, 36)),
 CARD('穂の多いものは', '身分の高い人のために、という話も。'),
 PH('tearoom', text=T(None, '茶室の裏の小さな部屋')),
 bowl('届いたばかりの茶筌を', ('湯に通す', 1)),
 bowl('数回振り', ('手を止めた', 1)),
 CARD('もう少し、', '腰が欲しい。'),
 wk('指の腹で', ('穂先をそっとなでる', 1), hi='tips'),
 make(4, 'どの穂がどれだけ厚いか', ('それだけで伝わった', 1)),
 CL('village', text=T(None, '男は来た道を帰っていった')),
 CARD('注文の多さは、', '里の中に得意分野も生んだ。'),
 colors(hi=0, labels=one(['ある家は流派の形、別の家は穂の多い品'], 300, 36)),
 CL('craft2', text=T('互いの仕事を横目に', '腕を競い合う')),
 P('takaair', TAKA, (1700, 1200), text=T('1軒では届かない高さに', '里全体で近づいていった')),
 P('takawide', TAKA, (5000, 3600), rings=[PL(TAKA, '高山', 1, r=50)], text=T(None, '1つの里に集まっていたことが力に')),
 WK(3, '茶人の注文', 'この説も全てを語れない。', 'しかし、'),
 CARD('応えられる里が、', '初めからそこになければならない。'),
 CARD('育つ前の種を、', '誰がまいたのか。'),
 PH('juko', text=T('話はまた', '宗砌の伝説へ戻ってしまう')),
 # 08 使えば減る道具 (252-288)
 CH('08', '使えば減る道具', '説 4', B('chasen3', None, 1500, .4)),
 th4('説 4', hi=3),
 PH('teabowl', text=T(None, '茶碗は1つあれば何代も使える')),
 wk('だが茶筌は', ('使えば傷む', 1), broken=1),
 CARD('茶の湯を続ける限り、', '毎年のように新しいものが要る。'),
 CARD('つまり、', '注文が途切れない。'),
 dry('冬に竹を干して、春から削る暮らし', white=.8, sun=1),
 CL('craft', text=T('細かな手仕事は', '小さな里に向いていた')),
 CARD('大きな窯も', '水車も要らない。'),
 make(4, '小刀と膝の上の台', ('家の中でできる', 1)),
 fam(),
 CL('kitchen', text=T('家族が1つの品を', '囲んで働けた')),
 CL('meal', text=T(None, '雨の日の座敷を思い描いてみよう')),
 make(6, '穂の間に', ('黒い糸をくぐらせる', 1)),
 top('落ちた竹くずを集めながら', ('数を数える', 1), n=40, count=1),
 top(('1、2、3', 1), n=40, count=1),
 make(6, '外と内の穂が分かれ', ('花が開くように丸く', 1)),
 PH('chasen2', text=T(None, 'でき上がった1つを手のひらに')),
 CARD('羽根のように', '軽かった。'),
 wk('しかも', ('茶筌は軽い', 1)),
 PH('peddler', text=T('背負い籠いっぱいでも', '女や子どもが運べる')),
 CL('boat', text=T('峠を越えて町へ', '船で遠くへ')),
 CARD('重い焼き物や鉄の道具と違い、', '山あいの里でも不利にならない。'),
 CARD('小さくて軽いことが、', '里の暮らしを助けていた。'),
 WK(4, '使えば減る道具', 'この説も万全ではない。'),
 PH('basket', text=T('使えば減る竹の道具なら', '箸も籠も同じ')),
 CARD('それらは', '全国の里で作られてきた。'),
 CARD('需要が続く理由にはなるが、', '1か所に集まる理由にはならない。'),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 th4(hi=[0, 1, 2, 3]),
 P('takaair', TAKA, (1700, 1200), text=T('4つが重なる場所が', 'たまたま高山だったのか')),
 CL('craft2', text=T('それとも', '重なるように人々が努めてきたのか')),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 20軒の灯り (289-333)
 CH('09', '20軒の灯り', '茶筌のその後', B('takaair', TAKA, 1700, .4)),
 mtl([M1450, M1603, hi_(M1945)]),
 CARD('働き手が足りなくなり、', '一子相伝を続けられなくなった。'),
 CARD('技は', '里の人々に広く開かれた。'),
 CARD('秘伝が終わったことで、', '途絶えかけた仕事がつながった。', gold=1),
 CL('tea', text=T('戦後、茶道を習う人が増え', '作り手も増えていく')),
 BARS('茶筌を作る家', [('1970年頃', 50, '50軒ほど', True)], max=55, note='奈良県の資料による'),
 CL('tea2', text=T('茶道教室の増えた町へ', '里から茶筌が送り出された')),
 PH('teaphoto', text=T(None, '嫁入り前の稽古ごととして')),
 dry('その1本も、冬の田で干された竹だったかもしれない', white=.85, sun=1),
 CARD('安い外国産が入り、', '茶道を習う人も減った。'),
 BARS('茶筌を作る家', [('1970年頃', 50, '50軒ほど', False), ('2023年', 20, '約20軒', True)], max=55, note='奈良県の資料などによる'),
 PH('hachiku', text=T('材料のハチクも', '手に入りにくくなった')),
 CL('bamboo2', text=T('竹林は手入れする人がいなければ', '荒れてしまう')),
 CARD('茶筌の値段を見て、', '高いと感じる人もいるだろう。'),
 steps(hi=[0, 1, 2, 3, 4]),
 CARD('1人の職人が1日に', '作れる数は限られている。'),
 PH('matcha', text=T('1本ずつが', '誰かの朝の1服を支えている')),
 CARD('今も国産の茶筌の', '9割以上を担い続けている。', gold=1),
 make(4, '機械で割れても', ('味削りは任せられない', 1)),
 fiber('竹は1本ごとに', ('硬さも筋の通り方も違う', 1)),
 make(4, '刃を当てた瞬間の', ('手ごたえで決める', 1)),
 PH('matcha2', text=T('世界で抹茶が好まれ', '海外から里を訪ねる人も')),
 P('takawide', TAKA, (5000, 3600), rings=[PL(TAKA, '生駒市 高山', 1, r=50)], text=T('生駒市では', '夜の茶会と茶筌作りの見学も')),
 make(4, '小刀の先から', ('竹のくずがくるりと', 1)),
 CL('craft', text=T('その小さな音に', '遠くから来た人が耳を澄ます')),
 PH('kuyo', text=T('役目を終えた茶筌を納める', '茶筌供養')),
 CARD('使い捨てという言葉では', '片づけない。'),
 PH('chasen', text=T('消えていく道具だからこそ', 'ありがとうを伝えて見送る')),
 CARD('この国の物との付き合い方が', '表れているように思う。'),
 CARD('すごいと', '声高に言う必要はない。'),
 bowl('茶を飲む人は', ('穂の数など数えない', 1)),
 bowl('泡がきめ細かく', ('口当たりがやさしい', 1)),
 PH('chasen3', text=T('そう感じてもらえたなら', '削った人の仕事は果たされている')),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=0),
 th4('あなたはどの説？', hi=1),
 th4('あなたはどの説？', hi=2),
 th4('あなたはどの説？', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'コメント欄で'),
 COMMENT('茶道や竹細工の思い出も', 'ぜひお寄せください'),
 PH('tines', text=T('お手元に茶筌がありましたら', '穂先を光に透かしてみませんか')),
 PH('chasen', text=T('花のように開いた姿に', '500年の冬が重なっている')),
 COMMENT('高評価とチャンネル登録を', 'お願いいたします'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]

# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py'), encoding='utf-8').read())
# more pictures (owner's note: brighter, more photos that match the words): line number → picture role, the card's words kept as the caption
EXTRA = {1: 'chasen', 11: 'chasen2', 50: 'matcha2', 60: 'jian', 61: 'songbook', 63: 'tangyin', 66: 'utensils', 74: 'mizusashi', 80: 'kettle', 82: 'kyotoview',
         98: 'bamboo_p', 99: 'bamboosnow', 139: 'hokusaibamboo', 148: 'grovescreen', 170: 'bamboopath', 215: 'fukiage', 216: 'snowgrove', 226: 'osen',
         231: 'kitano', 242: 'teahouse_p', 245: 'oribe', 269: 'chasen2', 273: 'sakai', 297: 'teaphoto'}
for n, role in EXTRA.items():
    c = S[n - 1]
    if '_role' in c: print('role', n, c['_role'], '->', role); c['_role'] = role; continue
    if '_clip' in c: print('clip kept', n, c['_clip']); continue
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
BGCLIP = {4: 'craft', 9: 'fan', 12: 'kasuga', 17: 'terrace', 19: 'kasuga', 20: 'kasuga', 43: 'potter', 45: 'honganji', 47: 'fan', 52: 'teahouse', 56: 'train', 64: 'teapick', 65: 'teapick', 66: 'kinkaku', 68: 'chionin', 69: 'chionin', 70: 'chionin', 73: 'teahouse', 80: 'craft', 82: 'heian', 84: 'toji', 85: 'toji', 94: 'craft', 100: 'grove', 104: 'boards', 105: 'boards', 106: 'boards', 107: 'boards', 108: 'boards', 121: 'craft', 127: 'craft2', 131: 'fan', 147: 'grove', 157: 'fan', 165: 'craft', 167: 'craft2', 175: 'craft2', 176: 'craft', 177: 'craft', 178: 'fan', 179: 'craft2', 180: 'craft2', 181: 'craft', 184: 'craft', 185: 'craft', 186: 'craft', 190: 'teahouse', 192: 'craft2', 197: 'craft', 204: 'terrace', 205: 'terrace', 214: 'rice', 222: 'hoe', 223: 'hoe', 232: 'potter', 235: 'chionin', 239: 'fan', 243: 'craft2', 248: 'thresh', 249: 'thresh', 250: 'thresh', 256: 'teapick', 257: 'teapick', 260: 'potter', 270: 'fan', 274: 'winnow', 275: 'winnow', 278: 'craft2', 279: 'craft2', 287: 'kasuga', 288: 'kasuga', 291: 'street', 292: 'street', 293: 'street', 299: 'teahouse', 303: 'craft', 305: 'craft2', 307: 'fan', 316: 'kasuga', 318: 'meal', 319: 'meal', 333: 'kasuga'}
for n, role in BGCLIP.items():
    if S[n - 1]['layout'] not in ('card', 'rows'): print('bgclip skip', n, S[n - 1]['layout']); continue
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {22: '01', 58: '02', 91: '03', 138: '04', 173: '05', 198: '06', 224: '07', 252: '08', 289: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'bizen', 'kawara', 'chasen'}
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
       'title': '高山茶筌の謎', 'title_en': 'The Tea Whisks of Takayama', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）',
                   '写真・絵画・版画　' + '、'.join(artists) + 'ほか',
                   '　（パブリックドメイン・CC0：Wikimedia Commons、メトロポリタン美術館、シカゴ美術館ほか）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED).replace('、米国国立公園局 ソーガス製鉄所、米国国立公園局', '、米国国立公園局'),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、高山の茶筌づくりそのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '茶筌・茶碗の中・茶筌づくり・竹の切り口・木と竹・曲げ比べ・節・竹干しの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
