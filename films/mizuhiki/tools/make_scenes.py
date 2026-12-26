#!/usr/bin/env python3
"""Scene assignment for 水引 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (mizuhiki is this film's addition: gift envelopes with a band of cords, ribbon vs cord, the knots (蝶結び / 結び切り / あわじ結び),
paper twisted into koyori, fibres, colours, cords stretched 18 m and the squeeze with cloth and rod, boxes tied in red and white, a rice sheaf, the motoyui bundle,
home workers, four cords twisted into one — all schematics without figures; aizome (chain) is reused). Pictures and film: public domain / CC0 only; chosen by role (roles.py)."""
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

def MZ(mode, kicker=None, **kw): return {'layout': 'mizuhiki', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def left(l):   # labels at the left, the envelope moves right
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 170, 540, s=42, hi=hi, al='left')] if ls else []
def nz(knot='cho', *l, **kw): return MZ('noshi', '祝いの袋と水引（模式図）', knot=knot, labels=left(l), x=1380 if l else 960, **kw)
def rb(hi=None, *l): return MZ('ribbon', 'リボンと水引（模式図）', hi=hi, labels=one(l))
def share(*l): return MZ('share', '水引の産地', labels=one(l))
def ky(*l, **kw): return MZ('koyori', 'こより（模式図）', labels=one(l), **kw)
def cd(n=1, cap=None, sub=None, *l, **kw): return MZ('cord', '水引（模式図）', n=n, cap=cap, sub=sub, labels=one(l), **kw)
def co(hi=None, *l): return MZ('colors', '水引の色（模式図）', hi=hi, labels=one(l))
def kn(kind='cho', *l, **kw): return MZ('knot', '水引の結び方（模式図）', kind=kind, labels=one(l), **kw)
def kns(*l, **kw): return MZ('knots', '水引の結び方（模式図）', labels=one(l), **kw)
def l18(*l, **kw): return MZ('line18', '昔ながらの水引作り（模式図）', labels=one(l), **kw)
def sg(*l, **kw): return MZ('shigoki', 'しごき（模式図）', labels=one(l), **kw)
def fb(*l, **kw): return MZ('fiber', '和紙の繊維（模式図）', labels=one(l), **kw)
def bx(kind='sui', *l, **kw): return MZ('box', '贈り物の箱（模式図）', kind=kind, labels=one(l), **kw)
def sf(*l, **kw): return MZ('sheaf', '神への供え物（模式図）', labels=one(l), **kw)
def mt(*l, **kw): return MZ('motoyui', 'もとゆい（模式図）', labels=one(l), **kw)
def pp(stage=0, *l): return MZ('people', '内職の担い手（模式図）', stage=stage, labels=one(l))
def t4(*l, **kw): return MZ('twist4', '4本のこより？（模式図）', labels=one(l), make=1, **kw)

TH4 = [{'k': '説 1', 'name': '遣隋使の\n紅白の紐'}, {'k': '説 2', 'name': '明の箱の縄'}, {'k': '説 3', 'name': '神への\n供え物'}, {'k': '説 4', 'name': 'もとゆいの\n技'}]
def th4(kicker='贈り物に紐を結ぶ理由', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
N4 = ['遣隋使の紅白の紐', '明の箱の縄', '神への供え物', 'もとゆいの技']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
STEPS = [{'label': 'こより', 'sub': '紙をねじる', 'col': '#E9E1CF'}, {'label': '張り\n渡す', 'sub': 'およそ18m', 'col': '#D9C9A8'}, {'label': 'しごく', 'sub': '糊・4往復', 'col': '#FFFDF6'},
         {'label': '色を\n重ねる', 'sub': '赤・金・黒', 'col': '#C8323A'}, {'label': '切り\nそろえる', 'sub': '決まった長さ', 'col': '#E8C25A'}]
def steps(hi=None, **kw): return AZ('chain', '水引ができるまで', steps=STEPS, hi=hi, dt=.25, **kw)
WAY = [{'label': '木の皮', 'sub': 'こうぞ', 'col': '#8A6A48'}, {'label': '紙', 'sub': '漉く', 'col': '#F2ECDD'}, {'label': 'こより', 'sub': 'ねじる', 'col': '#E9E1CF'},
       {'label': '糊で\n固める', 'sub': 'しごく', 'col': '#FFFDF6'}, {'label': '結ぶ', 'sub': '人の手', 'col': '#C8323A'}]
def way(hi=None, **kw): return AZ('chain', '贈り物の上の結び目まで', steps=WAY, hi=hi, dt=.25, **kw)
ROOT = [{'label': '供え物を\n結ぶ心', 'sub': '足元の暮らし', 'col': '#D9C27E'}, {'label': '紅白\nという色', 'sub': '海の向こうから', 'col': '#C8323A'}, {'label': '紙の技', 'sub': '軽くて強い紐に', 'col': '#F2ECDD'},
        {'label': 'もとゆいの\n町', 'sub': '国中へ広める', 'col': '#E8C25A'}]
def roots(hi=None, **kw): return AZ('chain', 'どれか1つではないのかも', steps=ROOT, hi=hi, dt=.3, **kw)
E607 = ev(607, '遣隋使', '紅白の麻紐の話', 1); E752 = ev(752, '大仏の開眼', '奈良時代', -1); EHEI = ev(1000, '水引という呼び名', '平安時代（位置は目安）', 1)
EMURO = ev(1380, '紙のこよりへ', '室町時代のころ', -1); EMING = ev(1500, '明との貿易', '15〜16世紀', 1); E1672 = ev(1672, 'もとゆい作り', '1672年 飯田', -1)
E1871 = ev(1871, '髪を切る自由', '明治の布告', 1); ESHO = ev(1950, '鶴や亀の水引細工', '昭和に大きく育つ（目安）', -1); E1998 = ev(1998, '長野パラリンピック', '水引の冠', -1)
ALL = [E607, E752, EHEI, EMURO, EMING, E1672, E1871, E1998]
def tl(*which, note=None): return TL('水引の歩み', [550, 2050], 100, [hi_(e) if e in which else e for e in ALL], note=note)
JPV = {'c': [35.9, 137.6], 'w': 7}
ASIAV = {'c': [32.0, 121.0], 'w': 34}
IIDA = [35.515, 137.821]; EDO = [35.68, 139.77]; MINO = [35.42, 136.76]; NAGANO = [36.65, 138.19]; ASUKA = [34.47, 135.82]; CHANGAN = [34.27, 108.95]; NINGBO = [29.87, 121.55]; SAKAI = [34.57, 135.48]
S = [
 # はじめに (1-23)
 PH('hero', text=T('贈り物に、なぜ', '紙の紐を結ぶのか')),
 PH('newyear', text=T('正月が来ると', '子どもたちの手に小さな袋')),
 nz('cho', ('結婚の祝いにも、出産の祝いにも', 1)),
 nz('cho', ('紅白や金銀の細い紐', 1)),
 nz('kiri', cap='水引　紙でできた紐'),
 nz('cho', ('紐の絵が印刷されただけの袋も', 1), printed=1),
 nz('cho', '絵にしてまで残している', printed=1),
 PH('gift', text=T(None, '中の物を守る力はほとんどない')),
 cd(1, '重い荷を縛るには細すぎる'),
 nz('cho', ('何か大切なものが欠けたように見える', 1), bare=1),
 PH('ribbon_west', text=T('西洋にも', '贈り物にリボンをかける習わし')),
 rb('r'),
 rb('m'),
 kns(count=2),
 kns('祝いが伝わることも、失礼になることも', count=2),
 share(),
 MP(JPV, '長野県', pins=[PL(IIDA, '飯田', 1, hi=1), PL(NAGANO, '長野', 1)]),
 PH('iida', text=T('なぜ人は贈り物に', '紙の紐を結ぶようになったのか')),
 CL('mountain_town', text=T('その仕事は', 'どうしてこの町に集まったのか')),
 PH('hero2', text=T('今回は', '水引の結び目に隠された謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 紙なのに切れない紐 (24-65)
 CH('01', '紙なのに切れない紐', '水引とは何か'),
 PH('washi', text=T('まず', '水引とは何か')),
 ky('水引の芯は、紙'),
 ky(make=1),
 ky(('これを、こよりという', 1)),
 PH('koyori_old', text=T('昔は', '紙をとじるときにも')),
 CL('paper', text=T('紙の紐と聞くと', '頼りなく思えるかもしれない')),
 fb(),
 fb(force=1),
 ky(glue=1),
 ky(glue=1, bend=1),
 kn('awaji', sub='この性質が、美しい結び目を支えている'),
 cd(1, '1本だけで使うことは少ない'),
 cd(5, '5本をそろえて結ぶ'),
 cd(5, '5本の指を表すという見方も', '贈る人と受け取る人が手を取り合う姿'),
 cd(10, '結婚の祝いでは10本', '5本を2組合わせる'),
 nz('kiri', ('並ぶことで帯のような美しさ', 1), n=10),
 co(),
 co(0),
 co(None, '悲しみの席、関西では黄と白も'),
 co(None, ('色が変わるだけで、伝える心がまるで違う', 1)),
 kns(count=2),
 kn('cho'),
 kn('cho', pull=1),
 PH('birth', text=T('出産や進学', '何度あってもうれしい祝い')),
 PH('ochugen', text=T('お年玉やお中元の飾り', 'この形が多い')),
 kn('kiri'),
 kn('kiri', pull=1),
 PH('wedding', text=T('結婚のように', '一度きりであってほしい祝い')),
 kn('awaji'),
 kns(),
 kns(('ほどけるか、ほどけないか', 1), count=2),
 CARD('紐の性質そのものに、', '贈る人の願いが重ねられている。'),
 PH('shop', text=T('結び方の決まりは', '土地や時代で少しずつ違う')),
 kn('awaji', sub='関西では祝いごとに広く使うともいわれる'),
 CARD('どれが正しいかを', '競うものではない。'),
 CL('market', text=T('失礼がないようにと迷い', '店先で袋を選び直す')),
 CARD('その迷う時間までが、', 'すでに贈り物の一部になっている。'),
 CL('snow_mountain', text=T('1998年　長野', '冬のパラリンピック')),
 CL('snow_town', text=T('選手や海外の報道関係者にも', '飯田の水引細工が記念品に')),
 nz('awaji', ('文字を読めなくても、形の美しさは伝わる', 1)),
 tl(note='贈り物に紐を結ぶ習わしは、どこまで遡れるのか'),
 # 02 くれないと呼ばれた紐 (66-94)
 CH('02', 'くれないと呼ばれた紐', '水引の始まり'),
 tl(E607),
 tl(E607, note='607年、遣隋使の時代'),
 MP(ASIAV, '飛鳥時代', pins=[PL(CHANGAN, '隋の都', 1, hi=1), PL(ASUKA, '飛鳥', 1)]),
 PH('ship_old', text=T('隋の使者が同行し', '朝廷への贈り物を運んできた')),
 bx('sui'),
 PH('court', text=T('宮中への献上品に', '紅白の紐を結ぶように')),
 CL('daibutsu', text=T('大仏が造られるよりも', '100年以上も前の話')),
 tl(E607, note='もしこれが始まりなら、およそ1400年'),
 PH('asuka', text=T('文字の読める人が', 'まだ限られていた時代')),
 bx('sui', ('言葉より早く、特別な品だと知らせた？', 1)),
 cd(1, 'このころの紐は、まだ紙ではない'),
 cd(1, '麻である'),
 CARD('名前も違っていた。'),
 tl(EHEI, note='それより前は、くれないと呼ばれていたとされる'),
 CARD('では、なぜ', '水引という名になったのか。'),
 CARD('これにも、', 'いくつかの話がある。'),
 ky(('水のような糊を引いて固めたから？', 1), glue=1),
 tl(EMURO),
 tl(EHEI, EMURO, note='名前のほうが先にあった？'),
 PH('dye', text=T('色を付けた水に浸し', '引きながら染めた？')),
 CARD('名前1つをとっても、', '話はまっすぐにつながらない。'),
 PH('samurai', text=T('長い間', '朝廷や武家の世界のもの')),
 PH('town_people', text=T('町や村の人々にまで', '広まったのはずっとあと')),
 PH('meiji', text=T('明治になってから', '一般に広く使われるように')),
 CARD('昔からの決まりだと思っている結び方にも、', '意外と若いものがある。'),
 PH('craft', text=T('鶴や亀の水引細工', '昭和の時代に大きく育った')),
 CARD('古さと新しさが', '1本により合わされた紐。'),
 steps(),
 # 03 4往復のしごき (95-130)
 CH('03', '4往復のしごき', '水引ができるまで'),
 steps(hi=0),
 l18(),
 l18('手作業の現場の記録では、およそ18メートル'),
 l18(('何十本もの白い紙の糸が、風の中にまっすぐ並ぶ', 1)),
 CL('koto', text=T('空中に大きな琴を', '置いたような光景')),
 sg(),
 sg('布の糊に、白い土のような粉を混ぜたもの'),
 l18(walk=1),
 l18(('これを、しごきという', 1), walk=1),
 sg(),
 CARD('一度では終わらない。'),
 l18(walk=1, glue=1),
 l18(walk=1, glue=1, passes=1),
 sg('力が弱ければ糊が残り、強すぎれば切れる'),
 l18(('手の力を変えずに歩き続ける', 1), walk=1, glue=1),
 l18(walk=1, glue=1, passes=1, dist='1往復で36メートル・4往復でおよそ150メートル'),
 CL('work_day', text=T('それを何度も', '朝から繰り返す')),
 CL('machine', text=T('機械なら同じ力をかけ続けられる', '人の手はそうはいかない')),
 CL('handwork', text=T('疲れた夕方の1本も', '朝の1本と同じ太さと艶に')),
 CARD('その地味な正確さが、', '水引の値打ちを支えてきた。'),
 CL('weather', text=T('天気も', '味方に付けなければならない')),
 CL('weather2', text=T('湿った日には乾かず', '日差しと風が強ければ乾きすぎる')),
 PH('taisho', text=T('大正時代', '屋外で乾かす方法の特許')),
 steps(hi=3),
 steps(hi=3),
 steps(hi=4),
 cd(1, 'ようやく1本の水引になる', glue=1),
 CARD('だが、これは', 'まだ材料にすぎない。'),
 PH('craft', text=T('祝いの袋に結んだり', '鶴や亀に仕立てたり')),
 CL('hands', start=20, text=T('何本もの水引をそろえ', '指の腹で少しずつ曲げていく')),
 kn('awaji', sub='折り目を付ければ白い筋が残る'),
 CL('hands2', text=T('結ぶ仕事だけは', '今も人の手でしかできない')),
 way(),
 nz('kiri', ('贈り物の上に、小さな結び目を1つ', 1)),
 CARD('人はそこに、', '何を込めようとしたのだろうか。'),
 # 04 ねじれが生む強さ (131-167)
 CH('04', 'ねじれが生む強さ', '紙の紐の秘密'),
 fb(),
 fb('和紙の表面には、細長い繊維が無数に絡む'),
 PH('kozo', text=T('こうぞ', '木の皮から取った長い繊維')),
 fb(force=1),
 PH('straw_rope', text=T('藁1本は弱くても', '縄にすれば重い荷を支えられる')),
 fb(glue=1),
 fb(glue=1),
 ky(('あの上品な艶は、磨いた紙の肌が生む', 1), glue=1),
 CARD('水引は、思いつきでできた', '飾りではない。'),
 PH('papermaking', text=T('良い紙を漉く技', '細く均一にねじる技')),
 CL('paper2', text=T('糊の濃さと乾かし方を', '見極める目')),
 way(hi=3),
 ky(('水に弱い紙を、水の入った糊で強くする', 1), glue=1),
 CARD('この組み合わせも', '面白い。'),
 ky(glue=1, bend=1),
 CARD('いったん弱くなる時間を通り抜けて、', '紙は紐へと生まれ変わる。'),
 CARD('だが、なぜ贈り物に結ぶのかは', '見えてこない。'),
 CARD('紐の正体と習わしの始まりは、', '別の謎なのである。'),
 th4(),
 th4(hi=0),
 bx('sui', ('海の旅の無事を祈るものだった？', 1)),
 CL('sea', text=T('当時の航海は、行けば', '必ず帰れるものではなかった')),
 CL('sea2', start=25, text=T('小さな船で荒い海を越え', 'ようやく届いた品')),
 PH('court2', text=T('宮中の人々は', '特別な意味を感じ取った？')),
 CL('officials', text=T('想像', '飛鳥の宮の朝')),
 CL('officials2', start=10, text=T('運び込まれた箱の前に', '役人たちが並ぶ')),
 bx('sui', '角がすり減り、潮の匂いが残る', aged=1),
 bx('sui', ('紅と白の紐だけが、鮮やかな色を保つ', 1), aged=1),
 PH('court3', text=T('役人の1人が結び目に', '手を伸ばし、引っ込めた')),
 CARD('ほどいてしまうのが', '惜しかったのである。'),
 bx('sui', ('品よりも先に、結び目が心を動かした', 1), aged=1),
 WK(1, 'だが、この説にも', '弱点が見える。'),
 WK(1, '隋の使者が結んだのか、', '小野妹子が自ら結んだのか。'),
 WK(1, '伝わる中身が、', '資料によって食い違っている。'),
 WK(1, '当時の記録による裏付けは、', 'はっきり示されていない。'),
 WK(1, '後の世に整えられた', '言い伝えの可能性も残る。'),
 # 05 箱にかかった縄 (168-191)
 CH('05', '箱にかかった縄', '第2の説'),
 th4(hi=1),
 tl(EMING),
 MP(ASIAV, '15〜16世紀', pins=[PL(NINGBO, '明', 1, hi=1), PL(SAKAI, '日本', 1)]),
 bx('ming'),
 bx('ming', tag=1),
 PH('merchant', text=T('受け取った日本の人々は', '贈り物を飾る習わしだと考えた')),
 nz('kiri', '自分たちも贈り物に紅白の紐を'),
 CL('port', text=T('言葉の通じない相手から届いた品', '縄の色にまで意味を探す')),
 PH('foreign', text=T('異国の習わしを', '自分たちの礼の形に')),
 CARD('日本の暮らしには、そうして', '根付いたものが少なくない。'),
 CARD('勘違いから生まれた作法なら、', 'なんともおかしみのある話だ。'),
 tl(EMURO, EMING),
 CL('harbor', text=T('想像', '港の蔵の前')),
 CL('harbor2', start=22, text=T('船から下ろされた箱', '帳面を片手に行き来する商人')),
 bx('ming', tag=1),
 bx('ming', ('大切な品だから、こうして飾るのだろう', 1), tag=1),
 bx('ming', '縄を捨てずに、丁寧に巻き取った'),
 nz('kiri', ('次の年、得意先に届けた箱には紅白の紐', 1)),
 WK(2, 'だが、この説にも', '弱点がある。'),
 tl(EHEI, EMING),
 tl(EHEI, EMING, note='明との貿易より何百年も前に、名前を持つ紐があった'),
 WK(2, '縄の勘違いを伝える話も、', '当時の記録で裏付けられてはいない。'),
 WK(2, '広めるきっかけにはなっても、', '始まりとまでは言い切れない。'),
 # 06 神に供える結び目 (192-220)
 CH('06', '神に供える結び目', '第3の説'),
 th4(hi=2),
 sf(),
 PH('harvest', text=T('昔の人々は収穫した物を', '藁で束ねて神に供えた')),
 sf('ふだんの食べ物とは違うものになる'),
 sf(cap='清らかな品・神に差し上げるもの'),
 sf(('結び目が、そのしるし', 1), tie=1),
 PH('offering', text=T('神への供え物と', '人への贈り物が重なっていく')),
 nz('kiri', '大切な相手に渡す品にも、紐を結ぶ'),
 nz('kiri', ('私は心を込めてこれを整えました', 1)),
 nz('kiri', ('あなたの手に渡るまで、誰も開けていません', 1)),
 nz('kiri', '言葉にしなくても、結び目がそう伝える'),
 PH('samurai_gift', text=T('紙で包み、紐をかける作法', '武家の世で細かく整えられた')),
 PH('tsutsumi', text=T('包み方や結び方を見れば', '中身や相手への敬いがわかる')),
 CARD('結び目は飾りである前に、', '心の置き場所だった。'),
 CL('autumn_village', text=T('想像', '秋の村の社')),
 CL('rice_sheaf', text=T('刈り取ったばかりの稲の束', '膝の上でそろえる')),
 sf(tie=1),
 sf('少しゆがんだので、もう一度結び直す', tie=1),
 CARD('誰かに見せる', 'わけではない。'),
 sf(('結び目が真ん中に来るまで、手は止まらなかった', 1)),
 CARD('結ぶという動きは、', '人と人の間でも使われる言葉。'),
 CARD('縁を結び、', '約束を結び、', '実を結ぶ。'),
 CARD('結び目はいつも、', '何かが新しく始まる場所に置かれてきた。'),
 WK(3, 'だが、この説にも', '弱点がある。'),
 CL('farm_world', start=15, text=T('藁で束ねることは', '世界中の農村で')),
 WK(3, 'それがなぜ日本で、', '紅白に染めた紙の紐にまで？'),
 WK(3, 'その途中をつなぐ記録は', '乏しい。'),
 WK(3, '心の始まりは説明できても、', '水引という形の始まりまでは。'),
 # 07 まげを結んだ紐 (221-251)
 CH('07', 'まげを結んだ紐', '第4の説'),
 th4(hi=3),
 mt(),
 PH('heian_hair', text=T('平安時代の中ごろ', '紙の紐が髪を結うことにも')),
 PH('mage', text=T('江戸時代', '男はまげ、女は日本髪')),
 CL('nihongami', text=T('その根元をきつく縛る紐が', 'もとゆい')),
 PH('hairdresser', text=T('国中の人が毎日のように使う', '暮らしに欠かせない品')),
 MP(JPV, '長野県 飯田', pins=[PL(IIDA, '飯田', 1, hi=1)], caption='紙の町'),
 PH('kiso', text=T('周りの山にはこうぞが育ち', '水も豊か')),
 CL('mountain_road', start=6, text=T('平地の少ない山あいの町', '軽くて値打ちのある紙の品')),
 PH('porter', text=T('紙の紐なら', '人の背でも山を越えられる')),
 MP(JPV, '1672年 もとゆい作りを勧める', pins=[PL(MINO, '美濃', -1), PL(IIDA, '飯田', 1, hi=1), PL(EDO, '江戸', 1)]),
 PH('edo_shop', text=T('桜井文七', 'その名は江戸の町まで')),
 PH('edo_shop2', text=T('江戸に店を構え', '評判を呼んだとも')),
 mt(('文七もとゆい', 1)),
 tl(E1871),
 PH('danpatsu', text=T('男たちは', '次々にまげを落とした')),
 mt(cut=1),
 PH('workshop', text=T('想像', 'そのころの作業場')),
 cd(10, '売れ残ったもとゆいの束', pal='shiro'),
 ky(bend=1, glue=1),
 CARD('紙は切れず、', '折れもしない。'),
 CARD('これほどの紐が、', 'もう誰の頭にも要らないという。'),
 nz('cho', '妻が見つめていた、祝いの袋の水引'),
 cd(10, '赤い染料の入った器を引き寄せた'),
 CARD('髪を結ぶ技は、', '心を結ぶ技へ。'),
 PH('iida2', text=T('光沢のある丈夫な水引', '全国へ送り出していった')),
 WK(4, 'だが、この説にも', '弱点がある。'),
 WK(4, 'なぜ飯田に集まり、', '広く行き渡ったのかを教える話。'),
 tl(E607, EHEI, E1672, note='水引そのものは、それより前からあった'),
 WK(4, 'なぜ贈り物に紐を結ぶのか、', 'その問いには答えてくれない。'),
 # 08 決着はついていない (252-265)
 CH('08', '決着はついていない', '4つの説を並べる'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 roots(),
 roots(hi=0),
 roots(hi=1),
 roots(hi=3),
 t4(),
 CARD('最初に贈り物へ紐を結んだのは、', '誰だったのか。'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 09 飯田に残る手 (266-315)
 CH('09', '飯田に残る手', '今の水引'),
 PH('iida3', text=T('飯田では', '今も水引が作られている')),
 CARD('ただし、昔のまま', 'というわけではない。'),
 CL('factory', start=20, text=T('芯になる水引の多くは', '機械で作られるように')),
 l18(('手でしごく仕事を続ける所は、ごくわずか', 1)),
 CL('naishoku', start=20, text=T('祝いの品に仕立てる手仕事', '家々の内職が支えてきた')),
 PH('elder', text=T(None, '担い手は年を重ねている')),
 pp(0),
 pp(1),
 pp(1, ('90歳の作り手もいたという', 1)),
 nz('cho', '結納が減り、祝いの袋も印刷で', printed=1),
 CARD('結び目を必要とする場面そのものが、', '少なくなっている。'),
 CARD('手間をかけた物ほど、', '値段だけを比べられると苦しい。'),
 nz('cho', '機械で刷った紐の絵と、人が指で結んだ紐', printed=1),
 nz('cho', ('遠目には、ほとんど見分けがつかない', 1)),
 CARD('違いがわかるのは、', '手に取った人だけ。'),
 CARD('それでも、', '紐は途切れていない。'),
 CL('sumo', text=T('力士の大銀杏', '今も飯田のもとゆい')),
 CL('sumo2', text=T('土俵の上でぶつかり合っても', 'まげを支える紙の紐')),
 PH('kabuki', text=T('時代劇や歌舞伎の髪にも', '欠かせない紐')),
 CARD('新しい結び目も', '生まれた。'),
 kn('awaji', sub='耳飾りや髪飾り、正月の飾りにも'),
 PH('newyear2', text=T('祝いの席だけにあった紐を', 'ふだんの暮らしの中で')),
 co(None, '色の数も、昔とは比べものにならない'),
 kns(),
 CARD('変わったのは、', 'それを置く場所のほう。'),
 tl(E1871, note='同じ紙の紐で、別の道を見つけた'),
 kn('cho', pull=1, sub='ほどけては、結び直してきた'),
 kn('cho', sub='その歩みは、どこか蝶結びに似ている'),
 PH('home_old', text=T('古い引き出しの奥に', '使い終えた水引')),
 nz('cho', '祖母が祝いの袋から外して取っておいた'),
 CARD('輪ゴムも粘着テープもある時代に、', 'なぜか捨てられない。'),
 CL('wedding2', text=T('結婚の日にもらった袋を', '飾りごと大切に')),
 CL('children', text=T('お年玉をもらった子どもは', '真っ先に中をのぞき込む')),
 CARD('袋の結び目など、', '目に入らないかもしれない。'),
 CARD('それでいいのだと思う。'),
 CARD('すごいと声高に言う必要は、', 'ないのかもしれない。'),
 nz('cho', ('渡した人の手元で、心はもう結ばれている', 1)),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('思い出も楽しみにお待ちしています', '水引を結んだことのあるかたや'),
 PH('end', text=T('この正月、袋を開ける前に', '真ん中を見てみてください')),
 nz('cho', '印刷された絵でも、1本の紐が描かれている', printed=1),
 nz('awaji', ('誰かを思って手を動かした、名もない人の結び目', 1)),
 COMMENT('高評価とチャンネル登録をお願いします', 'この動画が少しでも面白かったなら'),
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
CHK = {24: '01', 66: '02', 95: '03', 131: '04', 168: '05', 192: '06', 221: '07', 252: '08', 266: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'mizuhiki'}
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
       'title': '水引', 'title_en': 'Mizuhiki: Why Tie a Paper Cord?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '水引の結び方・こより・しごき・箱の紐・もとゆいなどの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
