#!/usr/bin/env python3
"""Scene assignment for 金継ぎ (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; no joins), in order → scenes.json.
Layouts: index.html `L.*` (kin is this film's addition: a tea bowl with cracks and finishes (gold, silver, lacquer, hidden), pieces coming together,
staples, cord, the joint in section (麦漆・錆漆・塗り・金粉), the damp box (室), the moment to sow the gold, an urushi trunk with cuts, gold powders —
all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures and film: public domain / CC0 only; photos are chosen by role (roles.py). The script's section headings are chapter cards (CH)."""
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

def KN(mode, kicker=None, **kw): return {'layout': 'kin', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def bw(*l, k='器（模式図）', **kw):   # a tea bowl from the side
    kw.setdefault('tone', 'white'); kw.setdefault('cracks', ['a', 'b']); return KN('bowl', k, labels=one(l, 250), **kw)
def gold(*l, k='金継ぎ（模式図）', **kw): return bw(*l, k=k, fin='gold', **kw)
def two(a, b, *l, k='直し方の違い（模式図）', **kw):
    A_ = dict(tone='white', cracks=['a', 'b'], fin='hidden', label='目立たなく直す'); A_.update(a); B_ = dict(tone='white', cracks=['a', 'b'], fin='gold', label='金で見せる', hi=1); B_.update(b)
    return KN('bowl', k, two=[A_, B_], labels=one(l, 250), **kw)
def lay(upto, hi=None, *l, k='継ぎ目の断面（模式図）', **kw): return KN('layers', k, upto=upto, hi=hi, labels=one(l, 230, 38), **kw)
def muro(*l, k='室（模式図）', **kw): return KN('muro', k, labels=one(l, 250, 40), **kw)
def timing(hi=None, *l, k='金を蒔く時（模式図）', **kw): return KN('timing', k, hi=hi, labels=one(l, 300, 40), **kw)
def tree(*l, k='ウルシの木（模式図）', **kw): return KN('tree', k, labels=[LB(v if isinstance(v, str) else v[0], 1180, 420 + i * 70, s=42, hi=not isinstance(v, str), al='left') for i, v in enumerate(l)], **kw)
def powder(hi=None, *l, k='金の粉（模式図）', **kw): return KN('powder', k, hi=hi, labels=one(l, 300, 40), **kw)

TH4 = [{'k': '説 1', 'name': '茶人が見た\n景色'}, {'k': '説 2', 'name': '数千年続いた\n手当て'}, {'k': '説 3', 'name': '海を渡った\n青磁'}, {'k': '説 4', 'name': '蒔絵の\n職人の手'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def WK(n, name, txt, lead='だが、'): return CARD(*([lead] if lead else []), txt, kicker=f'説 {n} · {name}')
STEPS = [{'label': '集める', 'sub': '破片', 'col': '#CFC6B4'}, {'label': '貼る', 'sub': '麦漆', 'col': '#6B3B22'}, {'label': '埋める', 'sub': '錆漆', 'col': '#8A7A66'},
         {'label': '研ぐ', 'sub': '砥石・炭', 'col': '#5E6468'}, {'label': '塗る', 'sub': '黒や赤の漆', 'col': '#2A1712'}, {'label': '蒔く', 'sub': '金の粉', 'col': '#E8C25A'}]
def steps(hi=None, **kw): return AZ('chain', '金継ぎの手順', steps=STEPS, hi=hi, dt=.25, **kw)
ROOT = [{'label': '縄文の\n漆', 'sub': '直す知恵', 'col': '#2A1712'}, {'label': '奈良の\n金', 'sub': '749年', 'col': '#E8C25A'}, {'label': '蒔絵の\n技', 'sub': '平安〜', 'col': '#9E2B22'},
        {'label': '唐物', 'sub': '海を越えた器', 'col': '#9FC2AE'}, {'label': '茶の湯\nの目', 'sub': '景色を見る', 'col': '#5C6B4A'}]
def roots(hi=None, **kw): return AZ('chain', 'ひとつの見方', steps=ROOT, hi=hi, dt=.3, **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
E749 = ev(749, '金が採れる', '陸奥（今の宮城県）', 1); EHEI = ev(1000, '蒔絵が花開く', '平安時代', -1); ESONG = ev(1200, '龍泉窯の青磁', '南宋', 1)
EYOSHI = ev(1480, '足利義政', '室町幕府の将軍', -1); E1600 = ev(1600, '金継ぎが広まる', '16世紀末〜17世紀初め', 1); EEDO = ev(1760, '言い伝えが書かれる', '江戸の儒学者', -1)
E2008 = ev(2008, 'フリーア美術館', '金で繕われた器の展示', 1)
def atl(evs, **kw): return TL('金継ぎの歩み', [700, 2050], 100, list(evs), **kw)

WORLD = {'c': [30.0, 30.0], 'w': 270}
EASIA = {'c': [30.0, 122.0], 'w': 50}
JP = {'c': [37.0, 137.5], 'w': 16}
KANTO = {'c': [36.5, 138.5], 'w': 12}
TOHOKU = {'c': [38.5, 139.5], 'w': 13}
WASH = [38.9, -77.03]; JAPAN = [35.7, 139.7]; CHINA = [30.3, 120.2]; VIET = [21.0, 105.8]; KOREA = [37.0, 127.5]; LONGQ = [28.07, 119.14]; KYOTO = [35.01, 135.77]
HIGASHIM = [35.76, 139.47]; NIIGATA = [37.6, 138.9]; IWATE = [39.7, 141.15]; MIYAGI = [38.54, 141.13]; NARA = [34.69, 135.8]; YAMAGATA = [38.24, 140.36]; JOBOJI = [40.2, 141.3]; TOKYO = [35.68, 139.77]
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
 # はじめに (1-22)
 PH('k_hero', text=T('割れた器を', 'なぜ金で直したのか')),
 bw('器が割れたら、たいていは捨てる', split=.0, cracks=['a', 'b'], k='割れた器（模式図）'),
 bw('継ぎ目は、できるだけ目立たないように', fin='hidden', k='ふつうの直し方（模式図）'),
 gold('割れ目を漆で継ぎ、金の粉を蒔いて', ('傷を光らせる', 1), cracks=['a', 'b', 'c'], anim=3),
 PH('k1', text=T(None, '金継ぎ')),
 CARD('この技は今、', '海の向こうでも知られている。'),
 CARD('英語の記事でも、日本語のまま', '「キンツギ（Kintsugi）」', gold=1),
 PH('freer', text=T('ワシントン・フリーア美術館', '金で繕われた器の展示'), caption='2008年〜翌年'),
 MP(EASIA, kicker='並んだ焼き物の産地', pins=[PL(CHINA, '中国', -1), PL(VIET, 'ベトナム', -1), PL(KOREA, '朝鮮半島', 1), PL(TOKYO, '日本', 1, hi=True)]),
 CARD('不思議なのは、', 'ここである。'),
 PH('rivet1', text=T('割れた器を直す技なら', '世界のどこにでも')),
 bw('ひもで縛る　金具で留める　にかわで貼る', cracks=['a'], rope=1, staple=True, tone='earth', k='世界の直し方（模式図）'),
 two({}, {}, '傷を隠すどころか、金で飾る'),
 CARD('いつ、', '誰が始めたのか。', gold=1),
 PH('k2', text=T('割れる前より', '大切にされた器')),
 CARD('傷が増えたのに、', 'かえって値打ちが上がる。', gold=1),
 CARD('ふつうの物の考え方では', '説明がつかない。'),
 PH('tearoom', text=T('物と人との', '付き合い方')),
 PH('k3', text=T('今回は', '割れ目に金を走らせた謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 金の筋の正体 (23-52)
 CH('01', '金の筋の正体', '金継ぎとは'),
 PH('k4', text=T('まず', '金継ぎとは何か')),
 gold('金で器をくっつけている？', k='金継ぎ（模式図）'),
 CARD('だが、金そのものに', '接着の力はない。'),
 lay(1, 0, ('破片を貼り合わせているのは漆', 1)),
 lay(4, 3, '金は最後に、表面にだけ薄く'),
 lay(4, 0, ('支えているのは漆', 1), '光る金は化粧'),
 tree(('ウルシの木', 1), '幹に傷をつけて', '樹液を採る', n=5, anim=1),
 PH('lacquer1', text=T('漆', '乾くと硬く、水にも熱にも強い')),
 CARD('一度固まると、', '溶かすのは難しい。'),
 bw('ふたたび水や湯を入れられるほど丈夫に', fin='black', k='漆で継ぐ（模式図）'),
 CARD('ただし、', '漆は扱いにくい。'),
 PH('urushi_leaf', text=T('生の漆に触れると', '多くの人はかぶれる')),
 CARD('不思議なことに、漆は', '乾いた場所では固まらない。', gold=1),
 muro(('湿った空気の中で、ゆっくり固まる', 1)),
 CL('sun', text=T('日なたに出しても', 'かえって固まらない')),
 PH('rivet2', text=T('世界にも', '割れた焼き物を直す技')),
 bw('穴を開け、金属の留め具でつなぐ', cracks=['a'], staple=True, tone='celadon', k='中国の留め具の修理（模式図）'),
 PH('rivet3', text=T('ヨーロッパでも', '金具や接着剤で継ぐ')),
 bw('多くの修理が目指したのは、元の姿に近づけること', fin='hidden', k='ふつうの直し方（模式図） '),
 bw('継ぎ目は、なるべく目に入らないほうがよい', fin='hidden', k='ふつうの直し方（模式図） '),
 two({}, {}, '傷そのものを見せ場に変えた例は、多くない'),
 PH('k5', text=T('ひびの数だけ', '金の線が走る')),
 gold('稲妻のような細い線', ('欠けた口元を埋めた丸い跡', 1), cracks=['a'], chip=1, anim=2.5),
 PH('k6', text=T(None, '同じ割れ方は2つとない')),
 PH('k7', text=T(None, '同じ景色の器も2つとない')),
 PH('silver', text=T('金の代わりに', '銀で仕上げる直し方も')),
 two(dict(fin='black', label='漆の黒'), dict(fin='red', label='漆の赤', hi=0), k='仕上げの違い（模式図） '),
 PH('k8', text=T('多くの人の心をとらえたのは', 'やはり金の線')),
 CARD('漆で直すという発想は、', 'いつ生まれたのか。', gold=1),
 # 02 縄文の土器の繕い (53-75)
 CH('02', '縄文の土器の繕い', '数千年前の漆'),
 PH('jomon1', text=T('話は', '驚くほど古い時代に')),
 MP(KANTO, kicker='下宅部遺跡', pins=[PL(HIGASHIM, '東京都東村山市', 1, hi=True)]),
 PH('jomon2', text=T('縄文時代の後期から晩期', '低い湿地に人々が暮らした')),
 PH('jomon3', text=T('漆を採った木の杭', '漆を塗った土器')),
 tree(('横向きの傷が何本も', 1), '樹液を採るための傷', n=6, anim=1, k='ウルシの杭の傷（模式図）'),
 tree('横向きの傷が何本も', ('樹液を採るための傷', 1), n=6, k='ウルシの杭の傷（模式図）'),
 AZ('chain', '集落の暮らし', steps=[{'label': '木を\n育てる', 'col': '#5C6B4A'}, {'label': '樹液を\n採る', 'col': '#E9DCC0'}, {'label': '器に\n塗る', 'col': '#2A1712'}], dt=.4),
 PH('jomon4', text=T('すでに', '集落の暮らしの中に')),
 PH('jomon5', text=T('国立歴史民俗博物館の研究', '土器に残る漆の補修の跡')),
 two(dict(tone='earth', fin='none', label='割れた', hi=0), dict(tone='earth', fin='none', cracks=['c'], chip='open', label='欠けた', hi=0), k='壊れ方（模式図）'),
 CARD('壊れ方によって、直し方や', '使う漆の種類を変えていたらしい。'),
 bw('割れた所の内側と外側に、漆を厚く盛る', tone='earth', fin='black', cracks=['a'], anim=2, k='新潟県の縄文の鉢（模式図）'),
 CL('clay', text=T('粘土を集め、こねて、形を作り', '乾かして火にかける')),
 PH('jomon6', text=T('割れたから捨てる', 'では済まない道具')),
 CARD('縄文の人々が、漆に', '金をのせることはなかった。'),
 CL('gold_pan', text=T('749年', '日本で初めて金が採れた')),
 PH('daibutsu', text=T('今の宮城県で砂金', '大仏を飾るために都へ')),
 AZ('chain', 'そろったもの', steps=[{'label': '器', 'col': '#CFC6B4'}, {'label': '漆', 'col': '#2A1712'}, {'label': '金', 'col': '#E8C25A'}], dt=.4),
 atl([E749]),
 atl([E749, dict(E1600, hi=True)]),
 atl([E749, E1600, ev(1450, '室町時代に始まった', 'と書く本も', -1, True)]),
 CARD('始まりの時期にさえ、', 'まだ幅がある。', gold=1),
 # 03 2か月かかる修理 (76-124)
 CH('03', '2か月かかる修理', '金継ぎの手順'),
 steps(),
 steps(),
 bw('最初の仕事は、破片の確認', split=.0, k='破片（模式図）'),
 bw(('割れ口の汚れを落とす', 1), split=.0, k='破片（模式図）'),
 bw('細かなかけらも1つ残らず', split=.0, k='破片（模式図）'),
 bw('足りない部分は、後で埋める', cracks=['c'], chip='open', fin='none', k='欠け（模式図）'),
 lay(1, 0, ('麦漆', 1), k='麦漆（模式図）'),
 CARD('小麦粉を水で練り、', '生の漆を混ぜ合わせる。', kicker='麦漆'),
 CARD('小麦粉の粘りが、', '漆に接着の力を足す。'),
 bw('割れ口に塗り、ずれないように固定', split='join', tape=1, k='貼り合わせる（模式図）'),
 muro(('湿った箱の中で寝かせる', 1), tape=1),
 muro('室　20℃前後・湿り気70〜80%', tape=1),
 muro(('接着だけで10日ほど', 1), tape=1, days=10),
 CL('knife', text=T('はみ出した漆を', '刃物で削り取る')),
 lay(2, 1, ('欠けて開いた穴には錆漆', 1)),
 lay(2, 1, '錆漆＝砥の粉＋漆'),
 CARD('木の粉や繊維を混ぜた詰め物', '刻苧（こくそ）', kicker='深い欠けには'),
 CL('polish', text=T('室で固めて', '砥石や炭で平らに研ぐ')),
 lay(3, 2, ('黒や赤の漆を細い筆で塗り重ねる', 1)),
 CL('brush', text=T('塗っては乾かし', '研いでは塗る')),
 gold('半ば乾いたころ、柔らかな筆で金の粉を蒔く', anim=3, k='金を蒔く（模式図）'),
 timing(None, '早すぎれば沈み、遅すぎればつかない'),
 timing(1, ('触れたときのわずかな粘りで決める', 1)),
 muro('湿り気や気温で、乾く速さも変わる'),
 CARD('昨日と今日とでは、', '金を蒔く時刻が違う。', gold=1),
 gold(('磨くと、金の線が光を放つ', 1), cracks=['a', 'b', 'c'], glow=1.6, k='磨く（模式図）'),
 powder(None, '粒の大きさや形の違う金の粉'),
 powder(1, '細かな粉はやわらかく、粗い粉は強く輝く'),
 PH('k9', text=T('器の色や割れ方を見て', 'どの粉を使うか選ぶ')),
 bw('破片が足りないこともある', cracks=['c'], chip='open', fin='none', k='欠け（模式図）'),
 gold('漆を盛り上げて、形を作り足す', cracks=['c'], chip=1, k='欠けを埋める（模式図）'),
 bw(('別の器のかけらをはめ込む「呼び継ぎ」', 1), fin='gold', yobi=1, tone='white', k='呼び継ぎ（模式図）'),
 bw('色も模様も違うかけらが、1つの器に', fin='gold', yobi=1, tone='white', k='呼び継ぎ（模式図）'),
 CARD('1つの器を仕上げるのに', '1か月から2か月', kicker='工房によっては', gold=1),
 CL('factory', text=T('新しい器を買ったほうが', 'ずっと早くて安い')),
 CL('lab', text=T('現代の研究は', '補修の跡にも光を当てる')),
 MP(TOHOKU, kicker='2025年 金沢大学の研究', pins=[PL(IWATE, '岩手県の縄文時代晩期の遺跡', -1, hi=True)], caption='かご状の漆器をX線で調べた'),
 CARD('かごの底のあたりに、', 'ひもで繕った跡。', kicker='中を透かして見ると'),
 PH('jomon7', text=T('数千年前の', '誰かの手当て')),
 steps(hi=0), steps(hi=1), steps(hi=2), steps(hi=3), steps(hi=4), steps(hi=5),
 steps(hi=[0, 1, 2, 3, 4, 5]),
 PH('k10', text=T('なぜ人は', '傷を光らせたのか')),
 th4(),
 # 04 茶人が見た景色 (125-152)
 CH('04', '茶人が見た景色', '説 1'),
 th4(hi=0),
 PH('tea1', text=T('割れ目を美しいと見る目', '茶人の間で育った')),
 PH('bowl1', text=T('茶の湯では', '器の「景色」')),
 PH('bowl2', text=T('釉薬のむら、窯の焦げ', '思いがけない歪み')),
 PH('landscape', text=T('偶然のあとを', '山や川の眺めに見立てる')),
 PH('bowl3', text=T('整った器より', 'どこか崩れた器を好む')),
 PH('teahouse', text=T('飾り気のない静かな美しさ', 'わび')),
 CARD('高価で華やかな品を', 'ただ並べるのではない。'),
 PH('bowl4', text=T('古びたもの、欠けたもの', '深い味わいを見いだす')),
 gold('割れた器が、捨てられずに残る', k='茶人の目（模式図）'),
 PH('k11', text=T('割れ目もまた', '景色になる')),
 gold(('金の線は、器が生きてきた時間の記録', 1), cracks=['a', 'b', 'c'], anim=3, k='茶人の目（模式図）'),
 PH('k12', text=T(None, 'ひびの走り方は、その器だけ')),
 CARD('傷とは見ず、', '新しい眺めとして受け入れた。'),
 gold(('本阿弥光悦　赤楽茶碗　銘「雪峯」', 1), tone='raku', cracks=['a', 'b', 'c'], k='赤楽茶碗「雪峯」（模式図）'),
 PH('koetsu', text=T('本阿弥光悦', '江戸時代の初めにかけての芸術家'), caption='「雪峯」は国の重要文化財'),
 gold('焼くときにできたひびを漆で繕い、金を大胆に', tone='raku', cracks=['a', 'b', 'c'], anim=3, k='赤楽茶碗「雪峯」（模式図）'),
 PH('snow', text=T('雪をいただく峰', '金の筋から生まれた銘')),
 PH('tea2', text=T(None, '茶室の情景')),
 CL('tea', text=T(None, '金の筋が走る茶碗をそっと置く')),
 gold('両手で茶碗を回し、ひびの線を目で追う', cracks=['a', 'b', 'c'], anim=2.5, k='茶室で（模式図）'),
 PH('tea3', text=T(None, '器の来歴を静かに尋ねる')),
 CARD('割れたことが、', '器の話の始まりになる。', gold=1),
 WK(1, '茶人が見た景色', 'この説にも弱点がある。'),
 CARD('茶の湯の起こりと金継ぎの始まりを', '結びつける記録は、思いのほか少ない。'),
 PH('rikyu', text=T('千利休のころの茶の湯を伝える書物', 'はっきりした根拠は見つけにくい')),
 CARD('茶人が金継ぎを生んだのかどうかは、', 'まだわからない。', kicker='説 1 · 茶人が見た景色'),
 # 05 数千年続いた手当て (153-177)
 CH('05', '数千年続いた手当て', '説 2'),
 th4(hi=1),
 PH('jomon8', text=T('縄文から続く漆の手当てが', '形を変えて金継ぎに')),
 bw('縄文の人々は、割れた土器を漆で補った', tone='earth', fin='black', cracks=['a'], k='縄文の繕い（模式図）'),
 tree(('ウルシの木と', 1), 'それを使いこなす知恵', n=4),
 CL('clay2', text=T('手間がかかるからこそ', '壊れても捨てずに直す')),
 PH('jomon9', text=T('その暮らしの感覚が', '何千年も受け継がれた？')),
 lay(4, 3, ('金は、後からのせた飾り', 1)),
 lay(4, 0, ('大切なのは、漆で直すという土台', 1)),
 gold('土台が先にあったから、金を重ねる職人が現れた', anim=3, k='説 2（模式図）'),
 PH('jomon10', text=T(None, '縄文の集落の夕暮れ')),
 CL('fire', text=T(None, '炉のそばで、ひびの入った土器を')),
 bw('木べらで黒い漆をすくい、割れ目の内と外に', tone='earth', fin='black', cracks=['a'], anim=3, k='縄文の繕い（模式図）'),
 CL('fire2', text=T(None, 'その手元をじっと見ている')),
 CARD('乾くまで何日も', '待たなければならない。'),
 PH('jomon11', text=T('漆は', '直すためだけではなかった')),
 PH('jomon12', text=T('赤や黒の漆を塗り', '器を美しく飾る')),
 MP(TOHOKU, kicker='赤と黒の漆を塗り分けた土器', pins=[PL(YAMAGATA, '山形県の遺跡', -1, hi=True)]),
 CARD('直すことと飾ることが、', '同じ漆の中にすでに同居していた。', gold=1),
 WK(2, '数千年続いた手当て', 'この説にも弱点がある。'),
 CARD('縄文の補修と、16世紀ごろの金継ぎ。', 'その間に数千年の空白。'),
 CARD('間をつなぐ資料は、', '今のところ十分にそろっていない。'),
 two(dict(fin='black', tone='earth', label='漆で直す', hi=0), dict(tone='earth'), 'なぜ金で目立たせたのかは説明できない'),
 bw('もう一度使うための手当て', tone='earth', fin='black', cracks=['a'], k='縄文の繕い（模式図）'),
 PH('jomon13', text=T('割れ目を眺めて楽しんだ様子は', '土器からは読み取れない')),
 # 06 海を渡った青磁 (178-204)
 CH('06', '海を渡った青磁', '説 3'),
 th4(hi=2),
 PH('celadon1', text=T('替えのきかない', '高価な器')),
 PH('karamono', text=T('室町時代の武家や茶人', '唐物を大切にした')),
 MP(EASIA, kicker='海を越えた器', pins=[PL(LONGQ, '龍泉窯', -1), PL(KYOTO, '京都', 1, hi=True)], routes=[RT([[28.1, 119.2], [29.9, 122.2], [31.5, 126.5], [33.6, 130.2], [34.4, 133.0], [34.9, 135.3]], None, col='gold', dashed=1)]),
 bw('そんな器が割れたら', tone='celadon', split=.0, cracks=['a', 'b'], k='青磁の茶碗（模式図）'),
 PH('celadon2', text=T('東京国立博物館', '青磁の茶碗　馬蝗絆'), caption='（写真は同じ龍泉窯の青磁）'),
 MP(EASIA, kicker='南宋の龍泉窯', pins=[PL(LONGQ, '龍泉窯（12〜13世紀）', -1, hi=True)]),
 bw('底のひびは、金ではなく鎹で留められた', tone='celadon', cracks=['a'], staple=True, k='青磁の茶碗　馬蝗絆（模式図）'),
 PH('locust', text=T('鎹が大きなイナゴに見えた', '「馬蝗絆」')),
 CARD('よく知られた', '言い伝えはこうだ。'),
 PH('yoshimasa', text=T('室町幕府の将軍・足利義政', '代わりの品を中国に求めた')),
 bw('戻ってきたのは、鎹で留めた同じ茶碗', tone='celadon', cracks=['a'], staple=True, k='青磁の茶碗　馬蝗絆（模式図）'),
 PH('celadon3', text=T('留め具のついた姿こそ', '名品として愛された')),
 PH('kyoto', text=T('京都の豪商', '角倉家が持ち伝えた')),
 PH('celadon4', text=T('ひびの入った茶碗', '何代にもわたって守られた')),
 PH('sengoku', text=T('戦国の世', '名物の茶道具が重んじられた')),
 PH('nobunaga', text=T('織田信長', '名物の茶碗や茶入れを褒美に')),
 CARD('土地の代わりに', '茶碗をもらう。', gold=1),
 PH('chaire', text=T('それほどの器なら', '割れても手放すはずがない')),
 gold('直してでも手元に置きたい', tone='celadon', k='説 3（模式図）'),
 WK(3, '海を渡った青磁', 'この説にも弱点がある。'),
 two(dict(tone='celadon', fin='none', cracks=['a'], staple=True, label='馬蝗絆は鎹', hi=1), dict(tone='celadon', label='金継ぎ', hi=0), k='直し方の違い（模式図） '),
 CARD('金継ぎそのものの', '証拠にはならない。'),
 atl([EYOSHI, dict(EEDO, hi=True)]),
 CARD('室町幕府の記録に名前が見当たらない', 'この話には疑問がある', kicker='東京国立博物館の研究員'),
 CARD('傷を金で見せた理由には', '届かない。'),
 # 07 蒔絵の職人の手 (205-228)
 CH('07', '蒔絵の職人の手', '説 4'),
 th4(hi=3),
 PH('makie1', text=T('漆に金をのせる技', '職人の手元にそろっていた')),
 PH('makie2', text=T(None, '蒔絵')),
 PH('makie3', text=T('漆で描いた模様に', '金や銀の粉を蒔く')),
 atl([E749, dict(EHEI, hi=True)]),
 PH('makie4', text=T('お椀や箱や仏具を', '金の模様で飾る職人')),
 AZ('chain', '蒔絵の手順', steps=[{'label': '漆を\n塗る', 'col': '#2A1712'}, {'label': '金を\n蒔く', 'col': '#E8C25A'}, {'label': '研ぐ', 'col': '#5E6468'}, {'label': '磨く', 'col': '#C9B37A'}], dt=.35),
 PH('craftsman1', text=T('何百年も繰り返してきた職人', '継ぎ目に金を置くことは遠くない')),
 lay(4, 3, ('仕上げは、蒔絵とほとんど同じ', 1)),
 timing(1, '乾ききる前に金の粉を蒔き、磨き上げる'),
 PH('craftsman2', text=T('割れた器が漆の職人に', '得意な手で仕上げた？')),
 two({}, {}, '目立たなくするより、金で美しく'),
 PH('kyoto2', text=T(None, '京の町の工房')),
 bw('布に包んだ割れた茶碗', split=.0, k='割れた茶碗（模式図）'),
 CL('craft', text=T(None, '破片を光にかざし、黙って見つめる')),
 powder(None, '棚から金の粉の入った小さな筒'),
 gold(('隠すのではなく、この線を生かそう', 1), anim=3, k='説 4（模式図）'),
 CL('brush2', text=T(None, '筆先から細い金の線')),
 WK(4, '蒔絵の職人の手', 'この説にも弱点がある。'),
 atl([EHEI, E1600]),
 CARD('技があったのなら、なぜ', 'もっと早く広まらなかったのか。'),
 CARD('持ち主が良いと思わなければ', '広まりはしない。'),
 CARD('技は道具立てを説明できても、', '傷を愛でる心までは説明できない。', gold=1),
 # 08 決着はついていない (229-247)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0), th4(hi=1), th4(hi=2), th4(hi=3),
 th4(hi=[0, 1, 2, 3], note='どれか1つではない？'),
 roots(hi=[0, 1, 2]),
 roots(hi=[3, 4]),
 roots(hi=[0, 1, 2, 3, 4]),
 CARD('それでも、', 'わからないことは多い。'),
 PH('k13', text=T('修理の時期や職人の名', '記録に残らない')),
 gold('誰が初めて割れ目に金を蒔いたのか', anim=3, k='最初の1つ（模式図）'),
 CARD('最初の1つにたどり着く手がかりは、', 'まだ見つかっていない。'),
 gold('直されて使われ、また割れて直される', cracks=['a', 'b', 'c', 'base'], anim=3, k='重なる修理（模式図）'),
 PH('k14', text=T('修理の跡に修理が重なれば', '最初の繕いは見分けにくい')),
 CARD('器そのものが、', '自分の歴史を上書きしてしまう。'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 今も続く繕い (248-302)
 CH('09', '今も続く繕い', '金継ぎの今'),
 PH('craftsman3', text=T('金継ぎは長い間', '限られた人の技だった')),
 PH('urushi_leaf', text=T('漆の扱いには経験がいり', 'かぶれる心配もある')),
 PH('tea4', text=T('茶道具や美術品を直す', '漆の職人に頼むもの')),
 CL('factory', start=12, text=T('戦後', '暮らしの器は大きく変わった')),
 CL('factory2', text=T('工場で同じ形の皿や茶碗が', '安く手に入るように')),
 CL('shop', text=T(None, '割れたら新しいものを買えばよい')),
 PH('k15', text=T('金継ぎは', '遠い世界の話になりかけた')),
 CARD('風向きが変わったのは、', 'ここ数十年のことである。'),
 PH('k16', text=T('各地で', '金継ぎの教室が開かれるように')),
 CARD('2020年、家で過ごす時間が長くなると', '自宅でできる金継ぎの道具一式が人気に', gold=1),
 CL('workshop', text=T('若い世代や海外から来た人が', '漆の職人のもとで学ぶ')),
 PH('freer2', text=T('海外でも教室が開かれ', 'ワシントンの美術館で講座')),
 steps(),
 muro('小麦粉と漆で貼り、砥の粉と漆で埋め、室で何日も待つ', days=10),
 steps(hi=[3, 4, 5]),
 two(dict(fin='gold', label='合成の接着剤と金色の塗料', hi=0), dict(fin='gold', label='本物の漆で継ぐ', hi=1), '食器として長く使うなら', k='継ぎ方（模式図）'),
 PH('jomon14', text=T('縄文の人々が頼った漆が', '今も割れた器を支えている')),
 CARD('ただ、その漆を取り巻く', '事情は厳しい。'),
 CARD('国内で使われる漆の大半は、', '海外から輸入されたもの。'),
 MP(TOHOKU, kicker='国産の漆', pins=[PL(JOBOJI, '岩手県二戸市　浄法寺', 1, hi=True)]),
 tree(('1本の木から1年に', 1), '採れる漆は、ほんのわずか', n=8, anim=1),
 CL('forest', text=T('金の線の下に', '山の仕事も隠れている')),
 PH('temple', text=T('文化庁', '国宝や重要文化財の修理には国産の漆')),
 PH('temple2', text=T('古い建物を直す仕事と', '割れた器を直す仕事')),
 PH('cupboard', text=T(None, '台所の食器棚を思い出してみてください')),
 bw('口の欠けた湯のみ、ひびの入った茶碗', cracks=['c'], chip='open', fin='none', k='食器棚の奥（模式図）'),
 PH('cups', text=T('捨てるに捨てられず', 'なんとなく残してきた器')),
 CL('meal', text=T(None, '使ってきた家族の時間')),
 PH('miso', text=T(None, '朝の味噌汁をよそった茶碗')),
 PH('teacup', text=T(None, '客が来たときだけ出した湯のみ')),
 CARD('割れたからといって、', 'その時間まで消えてしまうのだろうか。'),
 gold(('消えない時間を、目に見える形に', 1), anim=3, k='金の線（模式図）'),
 CARD('新しく買い替えることを、', '責めるつもりはない。'),
 PH('jomon15', text=T('直して使い続ける道', '何千年も前から')),
 CARD('すごいと声高に言う必要は', 'ないのかもしれない。'),
 gold(('傷を隠さず、傷とともに生きる', 1), cracks=['a', 'b', 'c'], k='金の線（模式図）'),
 PH('k17', text=T('静かな知恵が', '1本の金の線に')),
 CARD('それだけを', '覚えておきたいと思う。'),
 gold('金の線を、指でそっとなぞってみてください', anim=4, k='金の線（模式図）'),
 lay(4, 3, ('わずかな段差の下に、割れた日のことと誰かの手間', 1)),
 PH('k18', text=T('割れる前よりも', '少しだけ多くの物語')),
 CARD('「繕う」には、縫い合わせるという意味と', 'うわべを整えるという意味がある。'),
 gold(('傷のありかを、はっきりと示す', 1), cracks=['a', 'b', 'c'], k='金継ぎの繕い（模式図）'),
 CARD('直したことを', '隠さない。', gold=1),
 PH('k19', text=T('この技の', 'いちばん不思議な点')),
 th4('どの説が真実に近い？'),
 th4('どの説が真実に近い？', hi=0), th4('どの説が真実に近い？', hi=1), th4('どの説が真実に近い？', hi=2), th4('どの説が真実に近い？', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('思い出のお話も、楽しみにお待ちしています', '金継ぎの器をお持ちのかた'),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('k20', text=T('それではまた', '次の謎で')),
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
CHK = {23: '01', 53: '02', 76: '03', 125: '04', 153: '05', 178: '06', 205: '07', 229: '08', 248: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'kin'}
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
       'title': '金継ぎ　割れ目に金を走らせた謎', 'title_en': 'Kintsugi: Why Mend with Gold?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする器や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '器・継ぎ目の断面・室・金を蒔く時・ウルシの木・金の粉の図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
