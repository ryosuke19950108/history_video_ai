#!/usr/bin/env python3
"""Scene assignment for 備前焼の赤い線の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; 藁は赤くない。土も赤くない。 is joined by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (bizen is this film's addition: a vessel with its marks — hidasuki, goma, sangiri, botamochi —, glazed vs yakishime in section,
the long climbing kiln, the firing curve, the rice field over the clay and the Jomon inlet, the surface under the microscope, the nested stack with straw —
all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only (The Met, the Art Institute of Chicago, Wikimedia Commons, Internet Archive) and GSI aerials; photos are chosen by role (R below).
The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('imbeair', 'imbewide', 'setowide', 'ogama')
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
def OBJ(k): return k in A and A[k]['z'] is None and k.split('_')[0] in ('met', 'cma', 'aic') and not any(w in k for w in ('print', 'screen', 'zeshin'))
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

LX = 1250   # label column right of the drawings
def BZ(mode, kicker=None, **kw): return {'layout': 'bizen', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def lbs(*a, x=LX, y=420, s=40, gap=64):
    """label column: strings, or (text, hi) pairs"""
    out = []
    for i, v in enumerate(a):
        t, h = (v, 0) if isinstance(v, str) else v
        out.append(LB(t, x, y + i * gap, s=s, hi=h))
    return out
def _L(l, kw, x=LX, y=420, s=40):
    if 'labels' in kw: return kw.pop('labels')
    return lbs(*l, x=kw.pop('lx', x), y=kw.pop('ly', y), s=kw.pop('ls', s))
def pot(*l, k='備前焼（模式図）', **kw): return BZ('pot', k, labels=_L(l, kw), **kw)
def glaze(*l, k='器の表面（断面の模式図）', **kw): return BZ('glaze', k, labels=_L(l, kw, 200, 300, 34), **kw)
def kiln(*l, k='窯（断面の模式図）', **kw): return BZ('kiln', k, labels=_L(l, kw, 200, 300, 38), **kw)
def curve(*l, k='窯の温度（模式図）', **kw): return BZ('curve', k, labels=_L(l, kw, 1300, 150, 34), **kw)
def strata(*l, k='田んぼの下（断面の模式図）', **kw): return BZ('strata', k, labels=_L(l, kw, 260, 900, 34), **kw)
def jomon(*l, k='縄文の入り江（模式図）', **kw): return BZ('strata', k, sea=1, labels=_L(l, kw, 260, 900, 34), **kw)
def micro(st, *l, k='器の表面（拡大の模式図）', **kw): return BZ('micro', k, stage=st, labels=_L(l, kw, 1260, 420, 36), **kw)
def stack(*l, k='窯詰め（断面の模式図）', **kw): return BZ('stack', k, labels=_L(l, kw), **kw)
HIDA = dict(kind='vase', tone='pale', hida=1)
STEPS = [{'label': '田の下の\n粘土', 'col': '#2B2622'}, {'label': '3年\n寝かせる', 'col': '#8A6A4A'}, {'label': '練って\n形に', 'col': '#D2AE84'}, {'label': '藁を巻き\n窯に詰める', 'col': '#DCC679'}, {'label': '10〜14日\n焚く', 'col': '#E0703A'}, {'label': '閉じたまま\n冷ます', 'col': '#8FD0E8'}]
def steps(hi=None, **kw): return AZ('chain', 'ひだすきができるまで', steps=STEPS, hi=hi, dt=.22, **kw)
FOUR = [{'label': '土', 'col': '#2B2622'}, {'label': '藁', 'col': '#DCC679'}, {'label': '火', 'col': '#E0703A'}, {'label': '時間', 'col': '#8FD0E8'}]
def four(hi=None, **kw): return AZ('chain', '赤が生まれる条件', steps=FOUR, hi=hi, dt=.3, **kw)
TH4 = [{'k': '説 1', 'name': '詰め物の\nいたずら'}, {'k': '説 2', 'name': '土が\n選ばせた道'}, {'k': '説 3', 'name': 'すり鉢の\n誇り'}, {'k': '説 4', 'name': '茶人の目'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E450 = ev(450, '須恵器の技が伝わる', '5世紀ごろ', 1); E550 = ev(550, '備前の近くにも窯', '6世紀なかば', -1); E1150 = ev(1150, '伊部で新しい焼き物', '平安時代の終わりごろ', 1)
E1250 = ev(1250, '茶褐色の器へ', '鎌倉時代の後半', -1); E1550 = ev(1550, '窯が巨大に', '室町の終わり〜江戸', 1); E1590 = ev(1590, '茶の湯の名品', '桃山時代', -1)
def htl(evs, **kw): return TL('備前焼の歩み', [400, 1700], 100, list(evs), **kw)
M40 = ev(1940, '海から桃山の備前', '瀬戸内海の沈没船', 1); M56 = ev(1956, '金重陶陽 人間国宝', '備前焼で初めて', -1); M17 = ev(2017, '日本遺産「六古窯」', '瀬戸・信楽などとともに', 1)
def mtl(evs, **kw): return TL('昭和からの備前焼', [1930, 2030], 10, list(evs), **kw)
IMBE = [34.7386, 134.1611]; OGAMA = [34.73634, 134.15996]
BG_IM = B('imbeair', None, 3200, .38)
def PH(role, z0=1.0, z1=.86, **kw): return {'_role': role, 'z0': z0, 'z1': z1, **kw}   # a photograph chosen by role (R below)
def CL(role, start=0, **kw): return {'_clip': role, 'start': start, **kw}             # a film clip chosen by role
WEAKC = lambda n, name: CARD('だが、', 'この説だけでは足りない。', kicker=f'説 {n} · {name}')
S = [
 # はじめに (1-23)
 PH('hida', text=T('絵の具も塗らず', 'うわぐすりも掛けない')),
 pot(('燃えるような赤い線', 1), 'なぜ走っているのか', **HIDA),
 pot('淡い土の肌の上を', ('緋色の筋が斜めに横切る', 1), **HIDA),
 PH('hida2', text=T('筆で描いたように見えるが', '筆は使っていない')),
 pot(('描いたのは藁', 1), kind='vase', tone='pale', straw=1),
 CL('harvest', text=T('田んぼで刈り取った', 'あの稲の藁')),
 CARD('藁は赤くない。', '土も赤くない。'),
 kiln(k='窯の中（断面の模式図）', labels=[LB('2週間近く炎に包まれ', 200, 300, s=40), LB('1200度を超える熱', 200, 364, s=40, hi=1)]),
 pot(('火が入れば', 0), ('藁はたちまち燃え尽きる', 1), kind='vase', tone='pale', straw=1, burn=1, glow=.8),
 pot('窯を開けると', ('藁は影も形もない', 1), kind='vase', tone='pale'),
 pot('藁が触れていた所だけ', ('鮮やかな赤に染まる', 1), **HIDA),
 CARD('消えたはずのものが、', '色になって残る。', gold=1),
 PH('hida', text=T('この不思議な模様を', 'ひだすきと呼んできた')),
 CARD('緋色の', 'たすき。', gold=1),
 PH('kimono', text=T('着物の袖をくくる', '細い紐に見立てた')),
 P('imbewide', IMBE, (9000, 6000), rings=[PL(IMBE, '備前市伊部', 1, r=70)], text=T('岡山県の備前', 'およそ800年')),
 PH('glazed', text=T('色とりどりの器が出回っても', '土と炎だけの器を焼き続けた')),
 CARD('なぜ', '塗らなかったのか。'),
 CARD('藁の赤は', 'どうやって生まれたのか。'),
 PH('mizusashi', text=T('今回は', '備前焼の赤い線の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 土だけの器 (24-59)
 CH('01', '土だけの器', 'うわぐすりを使わない焼き物', B('tsubo', None, 1500, .4)),
 PH('glazed', text=T('焼き物の多くは', '表面にうわぐすり')),
 glaze(side='glaze', labels=[LB('灰や石の粉を水に溶き、焼けば薄いガラスの膜に', 200, 300, s=34)]),
 PH('glazed2', text=T('ご飯茶碗の', 'つやつやした肌')),
 glaze(side='glaze', labels=[LB('水がしみず、汚れも落ちやすい', 200, 300, s=34)]),
 PH('painted', text=T('色や絵を', '楽しむこともできる')),
 glaze(labels=[LB('備前焼には、その膜がない', 200, 300, s=34, hi=1)]),
 glaze(side='yaki', labels=[LB('高い温度で長く焼き、粒どうしを固く結びつける', 200, 300, s=34)]),
 glaze(side='yaki', labels=[LB('焼き締め', 200, 300, s=40, hi=1)]),
 PH('tsubo', text=T('ざらりとした中に', 'しっとりとした重み')),
 CL('wheel', text=T('叩けば', '金属を思わせる硬い音')),
 kiln(ash=1, k='模様は窯の中で生まれる（模式図）'),
 pot(('胡麻', 1), '薪の灰が溶けてついたもの', kind='jar', tone='brown', goma=True),
 pot(('桟切り', 1), '灰に埋もれて灰色や青みを帯びる', kind='jar', sangiri=1),
 pot(('牡丹餅', 1), '別の器を重ねた丸い跡', kind='plate', tone='brown', bota=1, h=300, by=760),
 pot(('ひだすき', 1), '藁を巻いて焼いたもの', **HIDA),
 ROWS('模様の名前', [('胡麻', '灰が溶けた粒'), ('桟切り', '灰に埋もれた跡'), ('牡丹餅', '重ねた跡'), ('ひだすき', '藁の跡')]),
 ROWS('模様の名前', [('胡麻', '', 1), ('牡丹餅', '', 1), ('桟（さん）', '', 1), ('襷（たすき）', '', 1)]),
 CARD('学者や貴族がつけた名では', 'なさそうだ。'),
 CL('firing', text=T('窯の前で働く人々が', '目に映ったままを口に')),
 pot(('胡麻', 1), '松の灰が黄色い粒になり肩に散る', kind='jar', tone='brown', goma=True),
 PH('goma', text=T('炒り胡麻を', 'ふりかけたように')),
 kiln(sangiri=1, k='桟切り（模式図）', labels=[LB('灰や炭に埋もれ、空気が足りない所', 200, 300, s=38)]),
 kiln(ash=1, air=1, labels=[LB('炎と空気と灰の通り道を', 200, 300, s=38), LB('器が記録する', 200, 364, s=38, hi=1)]),
 kiln(labels=[LB('窯のどこに置くかで', 200, 300, s=38), LB('姿は変わる', 200, 364, s=38, hi=1)]),
 pot('炎の当たる側と陰の側', ('1つの器に違う景色', 1), kind='jar', tone='brown', goma=True, sangiri=1),
 PH('tsubo2', text=T('だから同じものは', '2つとできない')),
 PH('hida2', text=T('作り手にも', '焼き上がるまでわからない')),
 pot('使い込むほどに', ('肌が落ち着いてくる', 1), kind='bowl', tone='brown', shine=1, h=420, by=820),
 pot('ざらついていた湯のみが', ('しっとりとつやを帯びる', 1), kind='bowl', tone='brown', shine=1, h=420, by=820),
 PH('tsubo', text=T('窯から出した時点では', 'まだ完成していない')),
 CARD('残りの仕上げは、', '使う人の手に任されている。', gold=1),
 PH('kame', text=T('この飾り気のない器を', '愛したのは日本の人々だけではない')),
 PH('mizusashi', text=T('メトロポリタン美術館', '桃山時代の備前の水差しや甕')),
 PH('tsubo2', text=T('名もない職人が作った', '古い壺')),
 PH('kame', text=T('うわぐすりのない茶色の器が', '世界の名品と並ぶ')),
 # 02 1000年前の窯の煙 (60-91)
 CH('02', '1000年前の窯の煙', '須恵器から備前焼へ', B('sue', None, 1500, .4)),
 PH('sue', text=T('備前焼の祖先', '須恵器')),
 htl([hi_(E450)]),
 kiln(fire=.8, k='斜面に築いた細長い窯（模式図）'),
 PH('sue2', text=T('軟らかな土器とは違う', '灰色で硬い器')),
 htl([E450, hi_(E550)]),
 CARD('やがて都の好みが変わり、', '須恵器の窯は姿を消していった。'),
 CARD('ところが備前の人々は、', '焼く技を手放さなかった。', gold=1),
 P('imbewide', IMBE, (12000, 8000), rings=[PL(IMBE, '伊部', 1, r=70)], text=T('平安時代の終わりごろ', '伊部の里で新しい焼き物')),
 PH('suribachi', text=T('壺と甕とすり鉢が', '主役になっていった')),
 htl([E450, E550, E1150, hi_(E1250)]),
 pot('鎌倉時代の前半まで', ('須恵器に近い灰色', 1), kind='jar', tone='brown', sangiri=1),
 kiln(air=1, labels=[LB('窯の中に空気をたっぷり', 200, 300, s=38, hi=1)]),
 pot('空気が多ければ', ('土の鉄分は赤く色づく', 1), kind='jar', tone='brown'),
 PH('rust', text=T('錆びた鉄が赤くなるのと', '同じ理屈')),
 pot('土の色が明るいから', ('赤がはっきり見える', 1), **HIDA),
 stack(saya=1, labels=lbs('大きな器や', ('さやと呼ばれる箱の中で', 1), x=1250, y=420)),
 stack(saya=1, labels=lbs('灰が直接かからない', ('地の色は淡く', 1), x=1250, y=420)),
 pot('白っぽい肌の上だからこそ', ('緋色の線が際立つ', 1), **HIDA),
 PH('kame', text=T('中世の備前焼は', '暮らしの道具')),
 ROWS('暮らしの道具', [('甕', '水をためる'), ('壺', '種もみをしまう'), ('すり鉢', '味噌をする')]),
 P('setowide', [34.62, 133.97], (90000, 72000), rings=[PL(IMBE, '伊部', 1, r=40)], text=T('丈夫だという評判が広まり', '港から船で各地へ')),
 PH('suribachi', text=T('投げても割れぬ', '備前すり鉢')),
 CARD('そんな言葉が', '今も伝わっている。'),
 htl([E450, E550, E1150, E1250, hi_(E1550)]),
 P('ogama', OGAMA, (300, 200), text=T('国史跡 伊部南大窯跡', number='53', unit='m超')),
 kiln(len='幅 5mほど', k='伊部南大窯（模式図）'),
 kiln(len='53m超', k='伊部南大窯（模式図）', labels=[LB('部屋を分けない1つながりの窯', 200, 300, s=38), LB('国内で最大の規模', 200, 364, s=38, hi=1)]),
 kiln(stackpots=1, k='伊部南大窯（模式図）', labels=[LB('里じゅうの器が詰め込まれ', 200, 300, s=38), LB('ともに焼かれた', 200, 364, s=38, hi=1)]),
 CL('smoke', text=T('その煙の中から', 'ひだすきは生まれた')),
 CARD('だが、いつ誰が最初に', 'その赤を見つけたのか。'),
 CARD('名前も年月も、', 'どこにも書き残されていない。'),
 # 03 縄文の海の泥 (92-135)
 CH('03', '縄文の海の泥', '赤い線ができるまで', BG_IM),
 steps(),
 steps(hi=0),
 strata(hi=2, labels=[LB('備前焼の土 ひよせ', 260, 272, s=40, hi=1)]),
 strata(dig=1, labels=[LB('冬の田を掘り返し、砂の層を除くと黒い粘土', 260, 900, s=34)]),
 strata(thick=1, labels=[LB('厚さはわずか数十センチ', 260, 900, s=34, hi=1)]),
 CL('rice', start=20, text=T('埋め戻し', '春にはまた田植え')),
 CARD('この粘土の生い立ちが', '驚くほど古い。'),
 jomon(),
 jomon(labels=[LB('今より海が陸の奥まで', 260, 900, s=34)]),
 jomon(labels=[LB('静かな入り江の底に、細かな泥が沈む', 260, 900, s=34, hi=1)]),
 CARD('備前焼は、', '縄文の海の泥でできている。', gold=1),
 steps(hi=1),
 PH('field', text=T('3年ほど', '野に置いて寝かせる')),
 PH('field', text=T('雨や霜に当てるうちに', '土はこなれて粘りを増す')),
 CL('clay', text=T('水に溶いて砂や木を除き', '土を合わせて練り上げる')),
 steps(hi=3),
 pot(('ここで藁が登場する', 1), kind='vase', tone='pale', straw=1),
 stack(labels=lbs('器と器がじかに触れると', ('くっついてしまう', 1))),
 stack(labels=lbs('間に藁を挟み', ('器に巻く', 1))),
 pot('ひだすきの藁は', ('もとは詰め物だった', 1), kind='vase', tone='pale', straw=1),
 kiln(k='窯詰め（模式図）', labels=[LB('焼き上がりを左右する', 200, 300, s=38, hi=1)]),
 kiln(k='窯詰め（模式図）', labels=[LB('炎はどこから入り', 200, 300, s=38), LB('どう流れるのか', 200, 364, s=38)]),
 kiln(ash=1, k='窯詰め（模式図）', labels=[LB('灰はどこに積もるのか', 200, 300, s=38, hi=1)]),
 kiln(stackpots=1, fire=0, k='窯詰め（模式図）', labels=[LB('1つずつ場所を決めていく', 200, 300, s=38)]),
 kiln(stackpots=1, fire=0, k='窯詰め（模式図）', labels=[LB('詰め終えるまで何日も', 200, 300, s=38)]),
 CARD('火をつける前に、', '勝負の半分は決まっている。'),
 CL('firing', start=6, text=T('火を入れたら', 'あせってはならない')),
 glaze(side='yaki', shrink=1, labels=[LB('熱に弱く、焼くと大きく縮む', 200, 300, s=34)]),
 CARD('急に熱すれば、', 'ひびが入って割れてしまう。'),
 curve(hi='slow'),
 curve(hi='hold', labels=[LB('1200度あたりまで', 1300, 150, s=34, hi=1)]),
 PH('pine', text=T('燃料は', '脂の多い赤松')),
 curve(hi='hold', labels=[LB('昼も夜も交代で', 1300, 150, s=34), LB('10日から14日', 1300, 214, s=40, hi=1)]),
 CL('firing2', start=3, text=T('炎の色と煙の勢いから', '窯の中を読む')),
 kiln(labels=[LB('薪の間隔が乱れれば', 200, 300, s=38), LB('温度は上下する', 200, 364, s=38, hi=1)]),
 CL('firing', start=14, text=T('夜更けの里に', '薪のはぜる音だけ')),
 CL('firing2', start=18, text=T('10日を超える夜を', '交代で越していく')),
 CARD('年に1度か2度しかない、', '失敗の許されない時間。'),
 kiln(cool=1, labels=[LB('焚き終えても', 200, 300, s=38), LB('すぐには開けられない', 200, 364, s=38, hi=1)]),
 curve(hi='cool'),
 curve(hi='cool', labels=[LB('この待つ時間が', 1300, 150, s=34), LB('後で大きな意味を持つ', 1300, 214, s=34, hi=1)]),
 four(),
 four(hi=3),
 # 04 藁が残した赤 (136-168)
 CH('04', '藁が残した赤', '顕微鏡で見えたもの', B('hida', None, 1500, .4)),
 pot(('なぜ藁の跡は赤くなるのか', 1), **HIDA),
 CARD('この謎に科学で挑んだ', '研究者たちがいる。'),
 pot('備前の粘土を円い粒に固め', ('上に藁を載せて焼く', 1), kind='plate', tone='pale', straw=1, h=260, by=740, k='岡山県の大学の実験（模式図）'),
 CARD('温度は', '1250度。', gold=1),
 curve(fast=1, k='冷ます速さを変えて（模式図）'),
 micro(0, '電子顕微鏡で', ('肉眼では見えない世界', 1)),
 micro(1, ('藁に含まれるカリウム', 1)),
 micro(1, '畑の肥料としても', '知られる成分'),
 micro(1, '熱い窯の中で', ('カリウムが土と出会う', 1)),
 micro(2, ('土の表面が', 0), ('ごく薄く溶ける', 1)),
 micro(2, ('深さは', 0), ('1ミリの20分の1ほど', 1), scale=1),
 micro(3, '透明な小さな板の形の', ('結晶が育つ', 1)),
 micro(3, 'サファイアやルビーと', ('同じ仲間の結晶', 1)),
 micro(4, 'ゆっくり冷えると板の縁に', ('赤い酸化鉄の粒', 1)),
 micro(4, '大きな塊になると', ('色がくすむ', 1)),
 micro(4, '小さな粒のまま散らばるから', ('鮮やかな赤', 1)),
 micro(4, '色のもとの鉄は', ('土の中にあった', 1)),
 pot('藁はそれを', ('呼び覚ましただけ', 1), kind='vase', tone='pale', straw=1, burn=1, hida=True),
 pot('土に混じったわずかな鉄が', ('緋色のたすきに', 1), **HIDA),
 curve(fast=1, k='冷ます速さ（模式図）'),
 micro(4, 'ゆっくり冷ませば赤く', ('速く冷ますと色は弱い', 1), fastcool=1),
 curve(hi='cool', labels=[LB('窯を閉じて待つ時間に', 1300, 150, s=34), LB('赤は育っていた', 1300, 214, s=40, hi=1)]),
 CARD('高い熱の中でも', '色あせない赤。'),
 micro(4, 'ごく小さな結晶が', ('規則正しく並ぶ', 1)),
 CL('harvest', start=12, text=T('最先端の材料のような話', '描いたのは田んぼの藁')),
 PH('hida2', text=T('1本の線が', '今の科学者を夢中にさせた')),
 CARD('仕組みは', '見えてきた。'),
 CARD('しかし、これは', '答えの半分でしかない。', gold=1),
 CARD('なぜそれを', '消さずに残したのか。'),
 CARD('なぜ土だけの器を', '選び続けたのか。'),
 CARD('顕微鏡では見えない', '理由があるはずだ。'),
 th4(),
 # 05 詰め物のいたずら (169-196)
 CH('05', '詰め物のいたずら', '説1', {'clip': 'X_firing', 'a': .4}),
 th4(hi=0),
 stack(labels=lbs('くっつきを防ぐために', ('藁を挟んだ', 1))),
 stack(red=1, labels=lbs('窯を開けたら', ('赤い跡がついていた', 1))),
 CARD('それだけのことだった', 'という見方だ。'),
 PH('hida3', text=T('組合の説明でも', '張りつきを防ぐ工夫')),
 micro(1, '藁の成分と土の鉄', ('初めは誰も狙っていない', 1)),
 kiln(stackpots=1, labels=[LB('1度にたくさんの器を焼く', 200, 300, s=38)]),
 stack(labels=lbs('甕の中に鉢', '鉢の中に皿', ('重ねて焼く', 1))),
 CL('firing', start=22, text=T('薪も人手も', '無駄にしない知恵')),
 stack(labels=lbs('重ねるほど', ('挟む藁も増える', 1))),
 stack(red=1, labels=lbs('赤い跡は', ('あちこちの器に', 1))),
 CARD('窯出しの朝を', '思い浮かべてみたい。'),
 kiln(cool=1, k='窯出し（模式図）', labels=[LB('まだ温かい窯の奥から', 200, 300, s=38), LB('器を手渡しで運び出す', 200, 364, s=38)]),
 stack(red=1, labels=lbs('甕の中から皿を取り出した少年', ('声を上げた', 1), s=36)),
 pot('皿に', ('火の跡がついている', 1), kind='plate', tone='pale', hida=1, h=300, by=760, lines=[[-.6, .45, .6, .3]]),
 CARD('年かさの職人は、', 'ちらりと見て笑う。'),
 CARD('藁の跡だ。', '水で洗っても落ちはしない。'),
 pot('少年はしばらく', ('指で赤い筋をなぞった', 1), kind='plate', tone='pale', hida=1, h=300, by=760, lines=[[-.6, .45, .6, .3]]),
 PH('straw', text=T('藁は', '里の暮らしのどこにでも')),
 PH('straw2', text=T('縄に、草履に', '屋根や壁にも')),
 CL('stacks', text=T('米を作る里なら', '秋には山のように')),
 PH('rice', text=T('足もとにあったものが', '生んだ赤')),
 CARD('この偶然は', '起きるべくして起きた？'),
 WEAKC(1, '詰め物のいたずら'),
 CARD('偶然の跡なら、', '傷や汚れとして嫌われてもおかしくない。'),
 CARD('商品としては', '模様のないほうがそろって見えただろう。'),
 CARD('偶然が起きたことと、美しいと思うことの間には', '大きな隔たりがある。', fs=60),
 # 06 土が選ばせた道 (197-223)
 CH('06', '土が選ばせた道', '説2', BG_IM),
 th4(hi=1),
 glaze(labels=[LB('うわぐすりは、土と縮み方が合わないとうまくいかない', 200, 300, s=34)]),
 glaze(shrink=1, labels=[LB('備前の土は焼くと大きく縮み、熱にも弱い', 200, 300, s=34)]),
 glaze(side='glaze', shrink=1, labels=[LB('ガラスの膜がついていけず、はがれたりひびが入る', 200, 300, s=34, hi=1)]),
 PH('jar2', text=T('人間国宝を紹介した記事も', '土の扱いの難しさに触れる')),
 strata(hi=2, labels=[LB('「決して品質のよい土とはいえない」', 260, 272, s=40, hi=1), LB('地質の専門家', 260, 330, s=28)]),
 PH('seto', text=T('瀬戸には瀬戸の', '有田には有田の土や石')),
 PH('arita', text=T('白い器に', '絵を描ける土地も')),
 strata(hi=2, labels=[LB('備前の足もとにあったのは', 260, 272, s=40), LB('縮みやすく気難しい黒い泥', 260, 330, s=40, hi=1)]),
 glaze(side='yaki', labels=[LB('それならば、塗らずに焼き締めるしかない', 200, 300, s=34, hi=1)]),
 curve(hi='slow', labels=[LB('長く焼く方法も', 1300, 150, s=34), LB('土を割らずに仕上げる工夫', 1300, 214, s=34, hi=1)]),
 CL('wheel', start=12, text=T('土をこねる手を', '描いてみよう')),
 PH('glazed', text=T('隣の国から手に入れた', 'うわぐすりを試す')),
 glaze(side='glaze', shrink=1, labels=[LB('肌がまだらに縮れていた', 200, 300, s=34)]),
 pot('隣の塗らない1つは', ('何事もなかったように', 1), kind='bowl', tone='brown', h=420, by=820),
 pot('失敗した茶碗を裏返し', ('そっと脇へ置いた', 1), kind='bowl', tone='brown', h=420, by=820),
 CARD('土がいやだと', '言っている。', gold=1),
 CARD('そう思ったのかも', 'しれない。'),
 strata(hi=2, labels=[LB('扱いにくい土は', 260, 272, s=40), LB('個性の強い土でもあった', 260, 330, s=40, hi=1)]),
 glaze(side='yaki', labels=[LB('低めの温度で締まり始め、塗らなくても水を通しにくい', 200, 300, s=34)]),
 pot('鉄分を含むから', ('炎の具合で色が変わる', 1), kind='jar', tone='brown', goma=True, sangiri=1),
 CARD('欠点だと思われた性質が、', 'かえって向いていた。', gold=1),
 CARD('けれども、', 'この説にも弱い所がある。', kicker='説 2 · 土が選ばせた道'),
 PH('painted2', text=T('江戸時代には備前でも', '白い焼き物や土を塗った品')),
 CARD('工夫すれば、', 'ほかの道もあったのだ。'),
 CARD('できなかったという理由だけでは', '語り尽くせない。'),
 # 07 すり鉢の誇り (224-250)
 CH('07', 'すり鉢の誇り', '説3', B('kame2', None, 1500, .4)),
 th4(hi=2),
 pot(('美しさよりも硬さ', 1), kind='suribachi', tone='brown', h=420, by=820, k='すり鉢（模式図）'),
 pot('すり続けても', ('すり減らず欠けない', 1), kind='suribachi', tone='brown', h=420, by=820, k='すり鉢（模式図）'),
 PH('kame', text=T('大きな甕なら', '水や油がしみ出さない')),
 glaze(side='yaki', labels=[LB('うわぐすりがなくても、その役目を果たせた', 200, 300, s=34, hi=1)]),
 CARD('塗る手間を省ければ、', '値段も抑えられる。'),
 P('setowide', [34.62, 133.97], (90000, 72000), rings=[PL(IMBE, '伊部', 1, r=40)], text=T('瀬戸内海に', '近いことも幸いした')),
 PH('port', text=T('船に積めば', '都や西国の港へ一気に')),
 PH('suribachi', text=T('各地の遺跡から', '備前のすり鉢')),
 PH('tsubo', text=T('飾りのない姿は', '役に立つことへの自信')),
 PH('port2', text=T('港の朝を', '想像してみたい')),
 CL('harbor', text=T('船べりに積まれたすり鉢', '買い手が疑わしそうに')),
 pot('塗りも絵もない', ('ただの茶色い鉢', 1), kind='suribachi', tone='brown', h=420, by=820, k='すり鉢（模式図）'),
 CL('harbor', start=25, text=T('船乗りが1つを取り', '板の上へ転がしてみせた')),
 pot('鈍い音がして', ('欠けもせずに止まる', 1), kind='suribachi', tone='brown', h=420, by=820, k='すり鉢（模式図）'),
 CARD('男は黙って', '財布のひもを緩めた。'),
 PH('kame', text=T('大きな甕を焼くには', '腕だけでなく度胸も')),
 pot('人の背丈に迫る甕', ('ひびが1本入れば売り物にならない', 1), kind='kame', tone='brown', h=640, by=930, k='大甕（模式図）', ls=36),
 ROWS('甕づくりの工夫', [('土の締め方', ''), ('乾かし方', ''), ('窯の中の置き場所', '')]),
 PH('kame2', text=T('備前の名は', '丈夫さの代名詞に')),
 CARD('塗らない肌は、', 'ごまかしのきかない肌でもあった。'),
 WEAKC(3, 'すり鉢の誇り'),
 CARD('日用品としての誇りは、', '塗らない理由にはなる。'),
 CARD('だが、赤い線を狙って出す', '理由にはならない。', gold=1),
 PH('arita2', text=T('江戸時代に', '軽くて白い磁器が広まる')),
 CARD('丈夫さは、', '永遠の武器ではなかった。'),
 # 08 茶人の目 (251-283)
 CH('08', '茶人の目', '説4', B('tearoom', None, 1500, .4)),
 th4(hi=3),
 PH('chinese', text=T('茶の湯の世界では', '中国から来た華やかな器')),
 PH('shigaraki', text=T('備前や信楽の素朴な器に', '美しさを見いだす')),
 PH('tearoom', text=T('わび茶の祖 村田珠光', '備前の名を書き残した1人')),
 CARD('完全に整ったものではなく、', 'どこか足りないものに心を寄せる。'),
 CARD('新しい物差しが', '生まれた。', gold=1),
 PH('mizusashi', text=T('桃山時代', '茶の湯の水差しや花入れ')),
 PH('hida', text=T('ひだすきを見どころとした', '名品が残る')),
 pot('詰め物の跡にすぎなかった赤い線が', ('器の主役に', 1), ls=36, **HIDA),
 PH('tearoom2', text=T('茶室の薄明かりを', '思い描いてみよう')),
 pot('床の間に', ('小さな花入れ', 1), kind='vase', tone='pale', hida=True, lines=[[-.6, .3, .6, .7]], k='花入れ（模式図）'),
 pot('淡い土色の肌に', ('赤い筋が1本だけ', 1), kind='vase', tone='pale', hida=True, lines=[[-.6, .3, .6, .7]], k='花入れ（模式図）'),
 CARD('客は身をかがめ、', '長いこと何も言わない。'),
 CARD('これは', 'どなたの絵ですか。'),
 CARD('火が', '描きました。', gold=1),
 pot('赤い線の出方は', ('人の手で決めきれない', 1), **HIDA),
 kiln(labels=[LB('藁の置き方を工夫しても', 200, 300, s=38), LB('炎は思いがけない返事', 200, 364, s=38, hi=1)]),
 PH('hida2', text=T('茶人たちが愛したのは', '予想のつかなさ')),
 CARD('人が作り、', '火が仕上げる。', gold=1),
 PH('mizusashi', text=T('手柄を半分だけ炎に譲る器', '静かな茶室に似合った')),
 CARD('この説にも', '疑問はある。', kicker='説 4 · 茶人の目'),
 htl([E450, E550, hi_(E1150), hi_(E1250), E1550, E1590]),
 CL('firing2', start=26, text=T('茶の湯の流行が去った後も', '窯の火は消えなかった')),
 CARD('茶人の目は光を当てたが、', '火をともしたのは別の誰か。'),
 th4(hi=[0, 1]),
 th4(hi=[2, 3]),
 th4(kicker='1つの長い物語の章？'),
 CARD('章をつなぐ言葉は', '残っていない。'),
 CARD('最初の赤を見た人は', '喜んだのか、しくじったと思ったのか。'),
 CARD('そこは永遠に', '空白のままかもしれない。'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、誠実に', '言えることの全てである。'),
 # 09 海から戻った手本 (284-318)
 CH('09', '海から戻った手本', '消えかけた焼き物', B('setowide', [34.62, 133.97], 88000, .4)),
 CARD('備前焼は、', '1度は消えかけた焼き物でもある。'),
 PH('arita2', text=T('江戸時代の後半から', '食卓には軽くて白い磁器')),
 PH('tiles', text=T('明治には', '土管や瓦を焼いて暮らしをつなぐ')),
 CARD('桃山の器をどう焼いたのか、', 'その勘どころは忘れられていった。'),
 CARD('流れが変わったのは', '昭和である。'),
 mtl([hi_(M40)]),
 P('setowide', [34.62, 133.97], (88000, 66000), text=T('海の底で長い時を過ごした器', 'かつての窯の力を物語る')),
 PH('mizusashi', text=T('それを手本に', '桃山の備前へ帰ろう')),
 CARD('金重陶陽', 'という陶工。', gold=0),
 CL('wheel', start=24, text=T('土を選び直し、焚き方を探り', '昔の肌を追い求めた')),
 mtl([M40, hi_(M56)]),
 P('imbeair', IMBE, (2600, 1700), rings=[PL(IMBE, '伊部', 1, r=60)], text=T('20余りの窯元', number='250', unit='人以上', note='作り手（2005年の資料）')),
 mtl([M40, M56, hi_(M17)]),
 P('imbeair', IMBE, (2200, 1500), text=T('秋の伊部', '備前焼まつり')),
 P('imbeair', IMBE, (2000, 1300), text=T(number='10', unit='万人ほど', caption='多い年の人出')),
 PH('kame', text=T('器を手に取り', '肌の景色を見比べる')),
 PH('hida3', text=T('同じものが2つとない', '選ぶ時間もまた長く')),
 CARD('それでも先行きは', '平らではない。'),
 strata(hi=2, labels=[LB('よい粘土は限られている', 260, 272, s=40, hi=1)]),
 strata(hi=2, labels=[LB('埋蔵量は決して豊富ではない', 260, 272, s=40), LB('地質の専門家', 260, 330, s=28)]),
 jomon(labels=[LB('縄文の海が残した泥は、使えば減るばかり', 260, 900, s=34, hi=1)]),
 PH('jar2', text=T('性質の違う土を合わせ', '先人の肌に近づける工夫')),
 pot('ひだすきは今では', ('電気の窯でも焼ける', 1), **HIDA),
 pot('器を藁で巻く手つきは', ('昔のまま', 1), kind='vase', tone='pale', straw=1),
 pot(('どこに巻けば', 0), ('どんな線が出るのか', 1), kind='vase', tone='pale', straw=1, lines=[[-.6, .2, .6, .5], [-.55, .7, .55, .45]]),
 kiln(labels=[LB('最後の表情は', 200, 300, s=38), LB('窯に任せるしかない', 200, 364, s=38, hi=1)]),
 CARD('思いどおりにならなかったことを', '思い出す。'),
 CARD('曲がってしまった', '柱の傷。'),
 pot('子どもが茶碗につけた', ('小さな欠け', 1), kind='bowl', tone='brown', shine=1, h=420, by=820),
 CARD('消したかった跡が、', 'かけがえのない印に見えてくる。', gold=1),
 PH('hida', text=T('ひだすきの赤も', '人の目の中で美しくなった')),
 CARD('すごいと声高に', '言わなくてもよいのだろう。'),
 pot(('藁は燃えて消え', 0), ('巻いた人の名も残らない', 1), kind='vase', tone='pale', straw=1, burn=1, hida=True),
 pot('ただ赤い線だけが', ('確かにそこにいたと告げる', 1), **HIDA),
 # おわりに (319-329)
 th4('あなたはどの説が真実に近いと思いますか'),
 th4('あなたはどの説が真実に近いと思いますか', hi=0), th4('あなたはどの説が真実に近いと思いますか', hi=1),
 th4('あなたはどの説が真実に近いと思いますか', hi=2), th4('あなたはどの説が真実に近いと思いますか', hi=3),
 COMMENT('コメント欄でお聞かせください', 'あなたのお考えを'),
 COMMENT('お話を楽しみにお待ちしています', '備前焼をお使いのかた、焼き物作りの経験があるかた'),
 PH('tsubo', text=T('食器棚の奥の茶色い器', '明るい所で眺めてみてください')),
 pot('縄文の海と田んぼの藁と', ('2週間の炎が描いた景色', 1), **HIDA),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('hida', text=T('それではまた', '次の謎でお会いしましょう')),
]
# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py'), encoding='utf-8').read())
# more pictures (owner's note: brighter, more photos that match the words): line number → picture role, the card's words kept as the caption
EXTRA = {14: 'hida3', 21: 'harimaze', 22: 'gakutei', 42: 'tiles', 55: 'goma3', 66: 'sue3', 67: 'tsubo2', 69: 'kame2', 83: 'speciality', 90: 'potters', 91: 'kilns',
         138: 'hida', 159: 'hida3', 165: 'chaire', 166: 'arita', 191: 'straw', 192: 'sparrow', 230: 'tsubo', 233: 'port2', 245: 'mizubase', 248: 'hida2',
         256: 'seto', 257: 'karatsu', 264: 'chaire2', 265: 'hida', 270: 'goma', 285: 'gourd', 289: 'yuga', 311: 'tamba', 314: 'hida3'}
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
BGCLIP = {118: 'saggar', 121: 'firing', 130: 'firing', 173: 'saggar', 181: 'saggar', 185: 'saggar', 186: 'saggar', 214: 'clay', 215: 'clay', 219: 'wheel',
          220: 'wheel', 221: 'glazing', 222: 'glazing', 223: 'glazing', 240: 'harbor', 246: 'harbor', 250: 'harbor', 99: 'rice', 302: 'stacks', 316: 'harvest'}
for n, role in BGCLIP.items():
    assert S[n - 1]['layout'] in ('card', 'rows'), (n, S[n - 1]['layout'])
    if 'clip:' + pick(role) in A: S[n - 1]['bg'] = {'clip': pick(role), 'a': .34}

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {24: '01', 60: '02', 92: '03', 136: '04', 169: '05', 197: '06', 224: '07', 251: '08', 284: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'bizen'}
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
       'title': '備前焼の赤い線の謎', 'title_en': 'The Red Lines of Bizen Ware', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）',
                   '写真・絵画・版画　' + '、'.join(artists) + 'ほか',
                   '　（パブリックドメイン・CC0：Wikimedia Commons、メトロポリタン美術館、シカゴ美術館）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED).replace('、米国国立公園局 ソーガス製鉄所、米国国立公園局', '、米国国立公園局'),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、備前の窯や作り手の現場そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '器と模様・器の断面・窯・温度・田んぼの地層・縄文の入り江・顕微鏡で見た表面・',
                   '窯詰めの図は、台本と研究の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
