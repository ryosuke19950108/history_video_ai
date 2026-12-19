#!/usr/bin/env python3
"""Scene assignment for 檜皮葺とヒノキの皮 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; no joins), in order → scenes.json.
Layouts: index.html `L.*` (hiwada is this film's addition: the roof in section, a hinoki trunk stripped of its bark, the thin living layer under the bark,
the harvest season, one tree stripped every 10 years, the 80-tree trial, roof outlines — all schematics without figures;
aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only (Wikimedia Commons, the Art Institute of Chicago, Cleveland, Rijksmuseum, the Met, Internet Archive / NARA) and GSI aerials;
photos are chosen by role (roles.py). The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('kiyomizu', 'izumo', 'itsuku', 'gosho', 'nagiso', 'zenkoji', 'kansai')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Utagawa Hiroshige': '歌川広重', 'Kitagawa Utamaro': '喜多川歌麿', 'Suzuki Harunobu': '鈴木春信', 'Utagawa Kuniyoshi': '歌川国芳',
      'Kawase Hasui': '川瀬巴水', 'Utagawa Hiroshige II (Shigenobu)': '二代歌川広重', 'Raimund von Stillfried': 'シュティルフリート', 'Felice Beato': 'ベアト', 'Kusakabe Kimbei': '日下部金兵衛'}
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
def CLIP(key, start=0, **kw): return {'layout': 'clip', 'clip': key, 'start': start, **kw}
def PF(img, z0=1.0, z1=.86, **kw):
    f = FULL(img)
    return P(img, None, (int(f * z0), int(f * z1)), **kw)
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'year', 'bg': kw.pop('bg', None), **kw}
def B(img, at=None, span=1500, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def AZ(mode, kicker=None, **kw): return {'layout': 'aizome', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def PL(at, label, side=1, **kw): return {'at': at, 'label': label, 'side': side, **kw}
def RT(a, b, label=None, **kw): return {'pts': [a, b], 'label': label, **kw}
def LB(text, x, y, sub=None, **kw): return {'text': text, 'x': x, 'y': y, 'sub': sub, **kw}
def BARS(kicker, items, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': [{'label': a, 'value': b, 'text': c, 'hi': h} for a, b, c, h in items], 'bg': kw.pop('bg', None), **kw}
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)

LX = 1250
def HW(mode, kicker=None, **kw): return {'layout': 'hiwada', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def lbs(*a, x=LX, y=420, s=40, gap=64, al='left'):
    out = []
    for i, v in enumerate(a):
        t, h = (v, 0) if isinstance(v, str) else v
        out.append(LB(t, x, y + i * gap, s=s, hi=h, al=al))
    return out
def _L(l, kw, x=LX, y=420, s=40, al='left'):
    if 'labels' in kw: return kw.pop('labels')
    return lbs(*l, x=kw.pop('lx', x), y=kw.pop('ly', y), s=kw.pop('ls', s), al=al)
def one(l, y=890, s=38):   # all labels on one line (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
# the roof in section sits low-left and rises to the right: labels go to the upper left
def roof(*l, k='檜皮葺きの断面（模式図）', **kw): return HW('roof', k, labels=_L(l, kw, 200, 330, 40), **kw)
def trunk(*l, k='ヒノキの幹（模式図）', **kw): return HW('trunk', k, labels=_L(l, kw, 1180, 420, 40), **kw)
def layers(*l, k='皮の内側（模式図）', **kw): return HW('layers', k, labels=one(l, 270, 38), **kw)
def ringv(*l, k='幹の切り口（模式図）', **kw): return HW('ring', k, labels=_L(l, kw, 1180, 440, 40), **kw)
def season(*l, k='皮をはぐ季節（模式図）', **kw): return HW('season', k, labels=_L(l, kw, 1180, 440, 40), **kw)
def cycle(n, *l, k='1本のヒノキから（模式図）', **kw): return HW('cycle', k, n=n, labels=one(l, 260, 36), **kw)
def pairs(*l, k='4つの大学の試験（模式図）', **kw): return HW('pairs', k, labels=one(l, 280, 38), **kw)
def graph(*l, k='幹の太さの変化（模式図）', **kw): return HW('graph', k, labels=one(l, 250, 36), **kw)
def tally(stage, *l, k='屋根1坪に要る皮（模式図）', **kw): return HW('tally', k, stage=stage, labels=one(l, 250, 36), **kw)
def tools(*l, hi=None, k='皮をはぐ道具（模式図）', **kw): return HW('tools', k, hi=hi, labels=one(l, 300, 38), **kw)
def rline(kind='hiwada', *l, k='屋根の線（模式図）', **kw): return HW('roofline', k, kind=kind, labels=one(l, 260, 38), **kw)
def sod(*l, k='北欧の屋根（模式図）', **kw): return HW('sod', k, labels=_L(l, kw, 1330, 700, 34), **kw)
TH4 = [{'k': '説 1', 'name': '倒れた木が\n教えた'}, {'k': '説 2', 'name': '山を守る\n知恵'}, {'k': '説 3', 'name': '季節を読む\n暦'}, {'k': '説 4', 'name': '神と帝の\n屋根'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
PATH = [{'label': '拾った皮', 'sub': '倒した木から', 'col': '#9C7A5E'}, {'label': '立ち木へ', 'sub': '足りなくなって', 'col': '#C8623E'}, {'label': '季節を\n学ぶ', 'sub': '失敗から', 'col': '#7FA8C9'}, {'label': '腕を\n磨く', 'sub': '厳しい注文', 'col': '#E9D46A'}]
def path(hi=None, **kw): return AZ('chain', '重なっていった道筋（ひとつの見方）', steps=PATH, hi=hi, dt=.3, **kw)
WORK = [{'label': '縄を\n掛ける', 'col': '#CDB27A'}, {'label': '登る', 'col': '#8A6A48'}, {'label': 'ヘラの\n手ざわり', 'col': '#D9B98A'}]
def work(hi=None, **kw): return AZ('chain', '身につけること', steps=WORK, hi=hi, dt=.3, **kw)
def WK(n, name, txt='ここにも足りない所がある。', lead='だが、'): return CARD(lead, txt, kicker=f'説 {n} · {name}')
E643 = ev(645, '皇極天皇の宮殿', '7世紀なかば・檜皮で葺かれたと伝わる', 1); E668 = ev(668, '近江の崇福寺', '檜皮で葺く（平安時代の歴史書）', -1); E752 = ev(752, '奈良の大仏', '開眼供養', 1)
E794 = ev(794, '平安京', '', -1); E1185 = ev(1185, '鎌倉時代', '今の形はこの後に整う', 1)
def atl(evs, **kw): return TL('檜皮葺きの始まり', [600, 1300], 100, list(evs), **kw)
JP = {'c': [35.0, 136.0], 'w': 17}
CHIBA = [35.2, 140.1]; WAKAYAMA = [33.9, 135.5]; YAMAGUCHI = [34.2, 131.5]; FUKUOKA = [33.6, 130.5]; KYOTO = [35.0116, 135.7681]; NAGANO = [35.6, 137.6]
ASUKA = [34.47, 135.82]; FUJIWARA = [34.502, 135.807]; HEIJO = [34.691, 135.796]; HEIAN = [35.02, 135.76]; OMI = [35.03, 135.86]; IGA = [34.77, 136.13]; KAN = [34.75, 135.85]
def kansai(text, places, routes=None, **kw): return P('kansai', KAN, (190000, 170000), rings=places, routes=routes, text=text, **kw)
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}
S = [
 # はじめに (1-16)
 PH('forest', text=T('生きた木の皮をはげば', '木は枯れてしまう')),
 trunk('何度皮をはいでも', ('立ち続けるヒノキ', 1), strip=.55, red=1),
 trunk('獣に皮を', ('食べられた木', 1), girdle=1, dead=1, hi='girdle'),
 trunk('根と葉のやり取りが', ('断たれてしまう', 1), girdle=1, dead=1),
 CARD('木にとって、皮は', '命綱なのである。', gold=1),
 PH('hinoki', text=T('10年おきに皮をはがれ', '100年を超えて生きる')),
 PH('kiyomizu', text=T('はがれた皮は山を下り', '清水寺や出雲大社の屋根に')),
 PH('itsukushima', text=T('やわらかな曲線の茶色の屋根', '木の皮でできている')),
 rline('both', '瓦でも板でもなく、なぜ皮だったのか'),
 trunk('木を枯らさずに', ('皮だけをいただく', 1), strip=.5, band=1, anim=1),
 CARD('文字に残る記録は', '驚くほど少ない。'),
 PH('hiwada', text=T('今回は', '檜皮葺きと皮を採る人々の謎')),
 CARD('檜の皮と書いて、', '「ひわだ」と読む。', gold=1),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 木の皮の屋根 (17-49)
 CH('01', '木の皮の屋根', '檜皮葺きとは', B('hiwada', None, 1500, .4)),
 roof('ヒノキの皮を', ('何重にも重ねる', 1), build=1),
 PH('hiwada2', text=T('遠くから見ると', 'なめらかな1枚の布')),
 PH('eave', text=T('軒先を見上げれば', 'その厚みに驚かされる')),
 roof('分厚い本の', ('小口のよう', 1), hi='eave'),
 roof('屋根の面の厚さは', ('10センチほど', 1), dim='thick'),
 roof('軒先はさらに厚く', ('刃物で切りそろえる', 1), hi='eave'),
 roof('皮を重ねる間隔', ('およそ1.2センチ', 1), dim='step'),
 roof('長さ75センチの皮を', ('少しずつ上へずらす', 1), dim='len'),
 roof('どこを切り取っても', ('何枚もの皮が重なる', 1)),
 roof('雨は表面を伝って流れ', ('中までは届かない', 1), rain=1),
 roof('皮を留めるのは', ('竹の釘', 1), hi='nails'),
 roof('鉄の釘ではなく', ('細く削った竹を打つ', 1), hi='nails'),
 PH('roofer', text=T('職人は釘を口に含み', '1本ずつ打ち込んでいく')),
 CARD('両手を空けておくための、', '昔ながらの工夫である。'),
 CARD('葺く前の支度にも、', '長い手間がかかる。'),
 PH('bark', text=T(None, '採ってきた皮はそのままでは使えない')),
 CARD('汚れた所を落として', '形をそろえる。'),
 CARD('2枚か3枚を重ねて叩き、', '1枚の皮に仕立て直す。'),
 BARS('屋根職人の仕事', [('下ごしらえ', 75, 'およそ4分の3', True), ('屋根の上', 25, '', False)], max=100, note='台本の数字による目安'),
 CL('handwork', text=T('屋根の上より', '地面に座って皮と向き合う時間')),
 PH('shrine', text=T(None, 'ひと目で日本のものだとわかる')),
 CARD('木の皮を屋根に使う知恵は、', 'ほかの国にもあった。'),
 sod('北欧には', ('白樺の皮に土と草', 1)),
 PH('hiwada3', text=T('ヒノキの皮だけを細かく重ねる技', '日本の外にはまず見られない')),
 rline('hiwada', '曲線を自在に描けるのも、皮ならでは', hi='curve'),
 rline('both', '硬い瓦では、なめらかな反りを出すのに苦労する'),
 rline('hiwada', 'しなやかな皮なら、建物の形に沿って寄り添う', hi='curve'),
 PH('shrine2', text=T('神社の屋根の優しい線', '素材が生んだ形')),
 PH('izumo', text=T('国の重要文化財だけで', '檜皮葺きの建物', '約700', '棟', note='林野庁の資料による')),
 CARD('ところが、その屋根は', '永遠にはもたない。'),
 CARD('30年から35年ほどで', '葺き替えの時期が来る。'),
 PH('forest2', text=T('今この瞬間も', 'どこかの山で次の屋根の皮が育つ')),
 # 02 飛鳥の宮の屋根 (50-77)
 CH('02', '飛鳥の宮の屋根', '檜皮葺きの始まり', B('asuka', None, 1500, .4)),
 CARD('この屋根は、', 'いつから始まったのか。'),
 atl([], note='古い記録をたどると、飛鳥の時代に行き着く'),
 atl([hi_(E643)]),
 atl([E643, hi_(E668)]),
 CARD('後の時代の書物で、慎重に見る必要はあるが', '1300年を超える歴史がある。'),
 atl([E643, E668, hi_(E752)], note='奈良の大仏より80年以上も前'),
 PH('tiles', text=T('ちょうど同じ頃', '瓦が広まっていた')),
 PH('tiles2', text=T(None, '瓦は大陸から伝わった最新の技')),
 CARD('重く、燃えにくく、', 'いかにも立派に見える。'),
 CL('toji', text=T('寺や役所の大きな建物は', '次々と瓦で葺かれた')),
 CARD('古い木の皮の屋根は', '姿を消していくはずだ。'),
 CARD('ところが、', 'そうはならなかった。', gold=1),
 CL('heian', text=T('平安京の宮殿', '儀式の大極殿は瓦で')),
 PH('shishinden', text=T('天皇が暮らす清涼殿や紫宸殿', '檜皮葺きだった')),
 rline('both', '公の場は瓦、暮らしの場は檜皮'),
 CARD('そんな使い分けがあったと', '考えられている。'),
 atl([E643, E668, E752, E794, hi_(E1185)]),
 roof('飛鳥の頃は竹の釘を使わず', ('細い木で上から押さえた', 1), asuka=1, k='飛鳥の頃の屋根（模式図・推定）'),
 roof('葺く皮の量も', ('今の半分以下か', 1), asuka=1, k='飛鳥の頃の屋根（模式図・推定）'),
 roof('700年、800年をかけて', ('少しずつ厚く美しく', 1), build=1),
 PH('fire', text=T('木の皮の屋根は', '燃えやすいという大きな弱み')),
 PH('fire2', text=T(None, '火事のたびに御殿は焼け、建て直された')),
 PH('palace', text=T('それでも人々は', '次の屋根をまた檜皮で葺いた')),
 CARD('便利さや丈夫さだけでは', '測れない理由があったはずだ。'),
 PH('shrine3', text=T('最新の瓦を知りながら', '木の皮を手放さなかった')),
 CARD('それどころか', '磨き続けた。', gold=1),
 PH('forest3', text=T('その屋根を支えていたのは', '山で皮をはぐ人々')),
 # 03 縄1本で木に登る (78-117)
 CH('03', '縄1本で木に登る', 'もとかわしの仕事', B('hinoki', None, 1500, .4)),
 CARD('原の皮の師と書いて、', '「原皮師（もとかわし）」', gold=1),
 season('仕事の季節は', ('決まっている', 1)),
 season('夏の終わりから', ('翌年の春先まで', 1)),
 season('春から初夏', ('木は盛んに水を吸い上げる', 1), hi='sap'),
 layers('この時期にはぐと、残すべき薄い層まで一緒にはがれる', spat=1, bad=1, k='春にはぐと（模式図）'),
 season('木の動きが', ('静かになるのを待つ', 1)),
 PH('hinoki2', text=T(None, '選ぶ木にも条件がある')),
 PH('hinoki3', text=T('林野庁の資料では', '樹齢80年以上のヒノキ')),
 CARD('若すぎる木の皮は薄く、', '屋根には向かない。'),
 PH('forest4', text=T('孫の代になってようやく使える木', '山の人々が育ててきた')),
 tools('道具は驚くほど少ない'),
 tools('木のヘラと、縄と、短い木の棒'),
 tools('ヘラはカナメモチという、とても硬い木', hi=0),
 tools('鉄の刃では、木を傷つけてしまう', hi=0),
 trunk('縄の端に棒を結び', ('幹に巻きつけて足場に', 1), rope=3, climb=1),
 trunk('交互に掛け替えながら', ('10メートル近くまで', 1), rope=7, climb=1, h10=1),
 layers('ヘラを差し込むのは、外の皮とその内側の薄い層の間', spat=1),
 layers('厚さにすれば、ほんのわずかな違い', hi='layer'),
 CARD('目では', '見えない。'),
 layers('手に伝わる感触だけを頼りに、ヘラを滑らせる', spat=1, hi='spat'),
 trunk('上へ引くと', ('長い帯のようにはがれる', 1), strip=.6, band=1, anim=1),
 trunk('下には', ('赤みを帯びたつややかな幹', 1), strip=.7, red=1),
 CARD('材に傷をつけずに差し込めるまで', '10年はかかる。', kicker='国有林の報告書'),
 CARD('熟練には', '20年以上が必要とも。', kicker='別の資料'),
 trunk('はぎ終えた幹は', ('しばらくひときわ赤い', 1), strip=.8, red=1),
 PH('forest5', text=T('林の中でその木だけが', '着物を脱いだように立つ')),
 trunk('年月がたつと', ('色は落ち着いていく', 1), strip=.8, red=.4),
 trunk('ある国有林の調査では', ('5年ほどで見分けがつかなく', 1), strip=.8, red=.08),
 cycle(1, '初めてはいだ皮は「荒皮」'),
 cycle(1, '硬くて割れが多く、使えるのは3割から5割'),
 layers('8年から10年ほど待つと、新しい皮が育ってくる', bare=1, regrow=1, k='皮が育ち直す（模式図）'),
 cycle(2, '2度目にはいだ皮は「黒皮」、ほとんど全てが使える'),
 cycle(4, '1度目より2度目、2度目より3度目'),
 cycle(6, 'はがれるほどに、よい皮を作るようになる'),
 tally('bundles', '長さ75センチに切りそろえ、30キロずつ束ねる'),
 tally('bundles', '屋根1坪に、およそ150キロ'),
 tally('trees', '1本の木から、ある年の記録で平均2キロあまり'),
 tally('trees', 'わずか1坪のために、60本を超える木に登る'),
 CARD('この手順を、たった1人が', '一代で思いつけるものだろうか。', gold=1),
 # 04 80本のヒノキ (118-149)
 CH('04', '80本のヒノキ', '皮をはいでも木は弱らないのか', B('hinoki2', None, 1500, .4)),
 trunk('本当に', ('木は弱らないのか', 1), strip=.7, red=.9),
 CARD('長い間、それは', '職人の言い伝えでしかなかった。'),
 PH('mountain', text=T(None, '山の持ち主の中には、心配する人も')),
 CARD('皮をはげば', '成長が止まるのではないか。'),
 PH('timber', text=T(None, '材木としての値打ちが下がるのでは')),
 CARD('皮採りを断る人が増え、', '屋根の材料が足りなくなった。'),
 MAP(JP, places=[PL(CHIBA, '千葉', 1, col='gold'), PL(WAKAYAMA, '和歌山', -1, col='gold'), PL(YAMAGUCHI, '山口', -1, col='gold'), PL(FUKUOKA, '福岡', -1, col='gold')], note='1998年　4つの大学の演習林が共同で試験'),
 MAP(JP, places=[PL(CHIBA, '千葉', 1, col='gold'), PL(WAKAYAMA, '和歌山', -1, col='gold'), PL(YAMAGUCHI, '山口', -1, col='gold'), PL(FUKUOKA, '福岡', -1, col='gold')], note='千葉・和歌山・山口・福岡の4か所'),
 pairs('太さのよく似たヒノキを2本ずつ組に、片方だけ皮をはぐ', strip=1),
 CARD('皮をはぐのは', '熟練の職人だ。'),
 pairs('80本の太さを毎年測り、一部は伐って中も調べた', strip=1),
 CARD('結果は', '2012年に発表された。'),
 graph('早いものは', ('2年で元の太さに', 1), hi='fast'),
 graph('6年たつと', ('8割の木が元の太さを超えた', 1), hi='six'),
 graph('9年間の成長の量', ('意味のある差は見られず', 1)),
 CARD('熟練した人が行うなら、成長に', '悪い影響を及ぼすことはないだろう。', kicker='研究者の結び'),
 CARD('大切なのは', '「熟練した人が」という条件。', gold=1),
 CARD('誰がはいでも', 'よいわけではない。'),
 PH('forest6', text=T('近畿と中国地方の国有林', '20年以上の試験')),
 CARD('そこでも、木の勢いや太り方に', '悪い影響は見られないという。'),
 CARD('試験の数字からは、', 'もう1つ大事なことが読み取れる。'),
 graph('元の太さに戻るまで', ('木によってずいぶん違う', 1)),
 graph('2年で戻る木も', ('9年で戻りきらない木も', 1), hi='slow'),
 PH('hinoki', text=T(None, '山の木は1本ずつ性質が違う')),
 cycle(6, '10年おきは、のんびりした木にも追いつく時間か'),
 ringv('欠かせないのは', ('皮の内側の薄い層', 1), hi='layer'),
 layers('そこで新しい細胞が生まれ、幹は太り、皮も作られる', cells=1, hi='layer'),
 layers('その層さえ残っていれば、木は着物を織り直せる', bare=1, regrow=1, cells=1),
 CARD('顕微鏡を持たない古代の人々が、', 'なぜそれを知ったのか。'),
 CARD('ここに、この技の', 'いちばん深い謎がある。', gold=1),
 th4(),
 # 05 倒れた木が教えた (150-173)
 CH('05', '倒れた木が教えた', '説 1', B('logging', None, 1500, .4)),
 th4('説 1', hi=0),
 PH('carpenter', text=T('ヒノキは古くから', '宮殿や寺の柱に')),
 PH('logging', text=T(None, '伐り倒した木は、まず皮をむく')),
 PH('timber2', text=T('柱を何百本も用意すれば', 'むいた皮は山のように')),
 CARD('捨てるには', '惜しい。'),
 PH('rain', text=T('水に強いことは', '雨の山で働く人なら誰でも')),
 PH('hut', text=T('仮の小屋の屋根に載せたら', '思いのほか長くもった')),
 CARD('そこから始まった、', 'という考えである。'),
 CARD('今でも伐った木から採る皮は', '「赤皮」と呼ばれる。'),
 BARS('屋根に使える割合', [('赤皮（伐った木）', 20, '約2割', True), ('荒皮（1度目）', 40, '3〜5割', False), ('黒皮（2度目から）', 95, 'ほぼ全て', False)], max=100, note='台本の数字による目安'),
 CARD('最初に手にした皮が', 'これだったことは十分に考えられる。'),
 CL('logc', text=T(None, '伐採の山を思い描いてみたい')),
 PH('rain2', text=T('夕立が来て', '倒した木のそばに駆け寄る')),
 CARD('むいたばかりの長い皮を頭からかぶり、', '肩を寄せて雨をやり過ごす。'),
 roof('しずくは皮の上を走り', ('足もとへ落ちていく', 1), rain=1, k=None),
 CARD('雨が上がったとき、', '1人が手にした皮を眺めている。'),
 PH('bark2', text=T('ヒノキの皮には', '樹脂や渋の成分が多い')),
 CARD('国有林の報告書は、', 'それが長持ちの理由だという。'),
 PH('forest7', text=T('山に転がる古い皮は', 'なかなか腐らない')),
 WK(1, '倒れた木が教えた', 'この説には足りない所がある。'),
 CARD('倒した木の皮を使うことと、', '立ち木から皮をはぐことは、まるで違う技。'),
 layers('倒した木なら、内側の層を傷つけても困らない', spat=1, bad=1),
 CARD('残す必要のないものを残す技は、', '材木の仕事からは生まれにくい。', gold=1),
 # 06 山を守る知恵 (174-199)
 CH('06', '山を守る知恵', '説 2', B('forest', None, 1500, .4)),
 th4('説 2', hi=1),
 kansai(T('都が造られるたびに', '近くの山から大木が消えた'), [PL(ASUKA, '飛鳥', 1, r=26, col='gold')]),
 kansai(T(None, '飛鳥から藤原京、平城京、平安京へ'), [PL(ASUKA, '飛鳥', 1, r=26), PL(FUJIWARA, '藤原京', -1, r=26), PL(HEIJO, '平城京', 1, r=26), PL(HEIAN, '平安京', 1, r=26, col='gold')],
        routes=[RT(ASUKA, FUJIWARA, None, col='gold', dashed=1), RT(FUJIWARA, HEIJO, None, col='gold', dashed=1), RT(HEIJO, HEIAN, None, col='gold', dashed=1)]),
 PH('timber3', text=T('宮殿や寺のために', '太いヒノキが次々と運び出された')),
 kansai(T('奈良時代には', '近江や伊賀の山からも'), [PL(HEIJO, '平城京', -1, r=26, col='gold'), PL(OMI, '近江', 1, r=26), PL(IGA, '伊賀', 1, r=26)],
        routes=[RT(OMI, HEIJO, None, col='gold', dashed=1), RT(IGA, HEIJO, None, col='gold', dashed=1)]),
 CARD('よい木が', '足りなくなっていたのだ。'),
 CARD('屋根のためにまで木を倒していては、', '山がもたない。'),
 trunk('立ったまま皮だけを', ('木は生き続け、いずれ柱にも', 1), strip=.6, red=.9),
 cycle(2, '10年待てば、また皮が採れる'),
 cycle(6, '伐れば1度きりの木が、何代にもわたって恵みを'),
 PH('mountain2', text=T(None, 'ある山の暮らしを想像してみよう')),
 PH('slope', text=T('年老いた父が', '息子を連れて斜面を登る')),
 trunk('1本のヒノキの前で', ('幹を手のひらで叩く', 1), strip=.7, red=.05, newbark=.85),
 trunk('これは', ('自分の父がはいだ木だ', 1), strip=.7, red=.05, newbark=.85),
 cycle(3, '次はお前が、その次はお前の子が'),
 trunk('かすかな継ぎ目を', ('指でなぞる', 1), strip=.7, red=.05, newbark=.85),
 PH('timber4', text=T('皮だけを運ぶのなら', '山道の苦労も軽くなる')),
 CARD('丸太は何十人もの力を要するが、', '皮なら人の背でも下ろせる。'),
 PH('village', text=T('木は山に残り', '屋根だけが里へ下りていく')),
 CARD('暮らしの理屈からも、', 'うまくできた仕組みだった。'),
 WK(2, '山を守る知恵', 'この説にも弱点がある。', 'ただし、'),
 CARD('山を守るために皮を採ったと書いた', '古い記録は見つかっていない。'),
 CARD('今の考え方を、', '昔の人に重ねているだけかもしれない。'),
 CARD('結果としてそうなったのか、', '初めから狙っていたのか。'),
 CARD('順番を確かめる', '手立てはない。'),
 # 07 季節を読む暦 (200-224)
 CH('07', '季節を読む暦', '説 3', B('mist', None, 1500, .4)),
 th4('説 3', hi=2),
 season('時期を誤れば', ('うまくいかない', 1)),
 layers('水が盛んに動く季節には、薄い層ごとはがれて木が傷む', spat=1, bad=1, k='水の動く季節（模式図）'),
 layers('動きの静かな季節なら、外の皮だけがきれいに離れる', spat=1, k='動きの静かな季節（模式図）'),
 CARD('この違いを知ることが、', '技の核心だった。', gold=1),
 season('木の様子を', ('暦のように読む', 1)),
 season('春にはいだ木は', ('弱った', 1), hi='sap'),
 season('秋にはいだ木は', ('元気だった', 1)),
 PH('village2', text=T('経験が何十年も村に蓄えられ', 'やがて決まりごとに')),
 PH('cedar', text=T('杉やサワラの皮をむく仕事', '樹液を採る仕事の知恵も')),
 PH('mist', text=T(None, 'ある秋の朝を思い浮かべてみたい')),
 trunk('霧の残る山で', ('幹にヘラを当てる', 1), strip=.35, spat=1, hi='spat'),
 layers('軽く押しただけで、皮がすっと浮き上がった', spat=1),
 layers('春には、木はべったりと皮をつかんで離さなかった', spat=1, bad=1),
 tools('その手ざわりを忘れないように', hi=0),
 PH('irori', text=T('夜、囲炉裏のそばで', '語られた話を子どもたちが聞く')),
 PH('village3', text=T('山は村の', '共有の財産だった')),
 CARD('1人が欲を出して時期を破れば、', '困るのは村の全員である。'),
 CARD('木のためであると同時に、', '人の争いを防ぐためでもあった。', gold=1),
 WK(3, '季節を読む暦', 'これにも答えられないことがある。', ''),
 CARD('はいだ木が無事かどうかは、', '何年も待たなければわからない。'),
 trunk('1度の失敗で', ('貴重な大木が傷む', 1), girdle=1, hi='girdle'),
 CARD('それほど危うい試みを、', 'なぜ続けることができたのか。'),
 CARD('よほど強い理由がなければ、', '途中でやめてしまうはずである。'),
 # 08 神と帝の屋根 (225-262)
 CH('08', '神と帝の屋根', '説 4', B('izumo', None, 1500, .4)),
 th4('説 4', hi=3),
 PH('izumo2', text=T('檜皮でなければならない建物が', '技を磨いた')),
 PH('shrine', text=T(None, '神社の多くは、瓦を使わなかった')),
 PH('tiles', text=T(None, '瓦は仏の教えとともに海を渡ってきた')),
 PH('shrine4', text=T('神々の社は', '木と草と皮の屋根を守った')),
 PH('shishinden2', text=T('宮中でも', '帝が暮らす御殿は檜皮で')),
 rline('both', '新しく立派な瓦があるのに、あえて木の皮を'),
 CARD('この国に昔からある姿を', '大切にする気持ちがあった。'),
 PH('itsukushima2', text=T('格の高い建物に使うとなれば', '求められる質も上がる')),
 CARD('傷んだ皮では', '許されない。'),
 tally('bundles', '厚みのそろった長い皮を、大量に、30年ごとに'),
 BARS('倒木の皮から立ち木の皮へ、荒皮から黒皮へ', [('赤皮（伐った木）', 20, '約2割', False), ('荒皮（1度目）', 40, '3〜5割', False), ('黒皮（2度目から）', 95, 'ほぼ全て', True)], max=100, note='屋根に使える割合（台本の数字による目安）'),
 PH('palace2', text=T(None, '宮殿の庭の情景を描いてみよう')),
 roof('葺き上がったばかりの屋根から', ('木の香りが漂う', 1), build=1),
 rline('hiwada', '離れた所から、そっと軒の線を見つめる', hi='curve'),
 rline('hiwada', 'かすかな波もない、すっとした曲線', hi='curve'),
 PH('mountain3', text=T('1枚1枚がどの谷の木から来たのか', '山の男は覚えている')),
 PH('kiyomizu2', text=T('2人は言葉を交わさず', '同じ屋根を見上げていた')),
 WK(4, '神と帝の屋根', 'この説も万能ではない。', 'けれども、'),
 CARD('注文が技を育てたことは説明できても、', '最初の一歩は説明できない。'),
 trunk('立ち木の皮をはいでよいと', ('初めて考えたのは誰か', 1), strip=.4, band=1),
 PH('sacred', text=T('神聖な山の木を', '傷つける怖さもあったはず')),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 th4(hi=[0, 1, 2, 3]),
 path(),
 path(hi=[0, 1]),
 path(hi=[2, 3]),
 path(hi=[0, 1, 2, 3]),
 CARD('しかし、それを', '書き残した人はいない。'),
 CARD('山の仕事は口と手で伝えられ、', '文字にはならなかった。'),
 trunk('木に聞くことが', ('できれば', 1), strip=.7, red=.05, newbark=.85),
 trunk('幹に残る継ぎ目は', ('誰がはいだのかまでは教えない', 1), strip=.7, red=.05, newbark=.85),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 25人の山仕事 (263-313)
 CH('09', '25人の山仕事', '檜皮のこれから', B('hinoki3', None, 1500, .4)),
 CARD('この技は、ほんの少し前に', '途絶えかけていた。'),
 CARD('昭和の終わり頃、', '皮を採る職人は減っていった。'),
 BARS('もとかわし（2000年代初めの国有林の報告）', [('全国で', 15, '15名ほど', True)], max=110),
 BARS('屋根の仕事にたずさわる人', [('屋根を葺く人', 100, '100人あまり', False), ('皮を採る人', 15, '15名ほど', True)], max=110),
 CARD('別の材料で急場をしのいだ', '建物もあったという。'),
 CARD('1999年から', '後継者を育てる研修が始まった。', kicker='全国社寺等屋根工事技術保存会'),
 PH('forest8', text=T(None, '国有林も山を開いた')),
 P('nagiso', None, (6500, 4800), text=T('長野県南木曽町', '「檜皮の森」')),
 P('nagiso', None, (5200, 3800), text=T('20年の間に、延べ', '皮をはいだ木', '約1万7000', '本')),
 CARD('集まった皮は', '約70トン。', gold=1),
 P('zenkoji', None, (1300, 950), text=T('それでも', '善光寺の本堂1棟分ほど')),
 CARD('研修を受けても、一人前として', '活躍できるのは2割ほど。'),
 trunk('高い木の上で', ('手の感触だけを頼りに', 1), rope=7, strip=.3, h10=1),
 BARS('もとかわし', [('2000年代初め', 15, '15名ほど', False), ('林野庁の資料', 25, '25名', True)], max=40, note='保存会の会員として活躍する人（林野庁の資料による）'),
 PH('hiwada4', text=T('日本中の檜皮の屋根が', 'その手にかかっている')),
 CARD('2020年、ユネスコ', '無形文化遺産に登録。', kicker='伝統建築工匠の技', gold=1),
 CARD('屋根を葺く技だけでなく、', '皮を採る技も名前を挙げて。'),
 PH('forest9', text=T(None, '山の仕事に、ようやく光が当たった')),
 CARD('身につけるには10年、', '熟練するには20年以上。'),
 work(hi=[0, 1, 2]),
 PH('mountain4', text=T(None, '頼りになるのは、山に入った日数だけ')),
 cycle(2, '一人前までの10年は、1本の木が皮を作り直す時間'),
 tools('ヘラと縄を使う基本の形は、今も昔のまま'),
 CARD('機械で木を抱え、一度に皮をむく', '方法は使われていない。'),
 layers('薄い層を見分けられるのは、人の手だけ', hi='layer', spat=1),
 cycle(2, '今日はいだ木の次の皮を採るのは、10年後の誰か'),
 cycle(3, 'その次は20年後'),
 trunk('本当の出来ばえは', ('次に登った人だけが知る', 1), rope=6, strip=.25, red=.2, newbark=.6),
 trunk('乱暴にはいだ跡は', ('幹に残り続ける', 1), girdle=1),
 trunk('丁寧な仕事もまた', ('黙って幹に残っている', 1), strip=.7, red=.05, newbark=.85),
 CARD('私たちの暮らしにも、', '似たことがあるのではないか。'),
 PH('kaki', text=T(None, '祖父が植えた柿の木')),
 PH('ume', text=T(None, '母が漬け方を教えてくれた梅')),
 CARD('受け取ったものを使い切らず、', '次の人の分を残しておく。'),
 CARD('特別なことだとは', '誰も言わなかった。'),
 CARD('当たり前の顔をして、', 'そうしてきただけである。'),
 CARD('すごいと', '声高に言う必要はない。'),
 trunk('はがされた幹の', ('つややかな赤い色', 1), strip=.8, red=1),
 trunk('傷ではなく', ('次の10年の始まりの色', 1), strip=.8, red=1),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=0),
 th4('あなたはどの説？', hi=1),
 th4('あなたはどの説？', hi=2),
 th4('あなたはどの説？', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'コメント欄で'),
 COMMENT('山のお仕事や木の思い出も', 'ぜひお聞かせください'),
 PH('eave2', text=T('お参りの後に', '少しだけ軒先を見上げてみてください')),
 PH('hinoki4', text=T('幾重にも重なる薄い皮の向こうに', '縄1本で木に登った人の背中')),
 COMMENT('高評価とチャンネル登録を', 'お願いいたします'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]

# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py'), encoding='utf-8').read())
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
    if isinstance(S[i].get('bg'), dict) and S[i]['bg'].get('img') and S[i]['bg']['img'] not in A: S[i]['bg'] = dict(S[i]['bg'], img=pick(S[i]['bg']['img'])) if pick(S[i]['bg']['img']) in A else None
if miss: print('no picture for', miss)
# cards over moving film (owner's note: real footage, not only stills) — line number → clip role
for n, role in BGCLIP.items():
    if S[n - 1]['layout'] not in ('card', 'rows', 'bars'): print('bgclip skip', n, S[n - 1]['layout']); continue
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {17: '01', 50: '02', 78: '03', 118: '04', 150: '05', 174: '06', 200: '07', 225: '08', 263: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'hiwada'}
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
       'title': '檜皮葺とヒノキの皮', 'title_en': 'Roofs of Cypress Bark', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0：Wikimedia Commons、シカゴ美術館ほか）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、檜皮の採取や葺き替えそのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '屋根の断面・ヒノキの幹・皮の内側・季節・試験・屋根の線の図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
