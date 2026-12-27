#!/usr/bin/env python3
"""Scene assignment for 姫路城の漆喰と海藻 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (himeji is this film's addition: the lime cycle, what goes into the tub, what each land mixed in, the seaweed, the pot,
the wall in cross-section, the trowel stroke, where the water goes, rice glue vs seaweed glue, pores, the makers, a keep turning white, one coat on stone —
all schematics without figures; aizome (chain) is reused). Pictures and film: public domain / CC0 only; chosen by role (roles.py)."""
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

def HJ(mode, kicker=None, **kw): return {'layout': 'himeji', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=250, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def cy(hi=None, *l): return HJ('cycle', '石灰の一生（模式図）', hi=hi, labels=one(l, y=200 if l else 250))
def mx(n=4, hi=None, *l, **kw): return HJ('mix', '漆喰の材料（模式図）', n=n, hi=hi, labels=one(l), **kw)
def wo(hi=None, *l): return HJ('world', '石灰に何を混ぜたか（模式図）', hi=hi, labels=one(l, y=250))
def sw(*l, **kw): return HJ('seaweed', '海藻（模式図）', labels=one(l), **kw)
def pot(stage='boil', *l, **kw): return HJ('pot', '海藻の糊を作る（模式図）', stage=stage, labels=one(l), **kw)
def wl(*l, **kw): return HJ('wall', '姫路城の壁の断面（模式図）', labels=one(l, y=200), **kw)
def tr(cap=None, *l, **kw): return HJ('trowel', '鏝で塗る（模式図）', cap=cap, labels=one(l), **kw)
def wa(kind='earth', *l, **kw): return HJ('water', '水はどこへ行くか（模式図）', kind=kind, labels=one(l), **kw)
def g2(hi=None, *l, **kw): return HJ('glue2', '石灰と糊の相性（模式図）', hi=hi, labels=one(l), **kw)
def po(*l, **kw): return HJ('pores', '漆喰の表面（模式図）', labels=one(l), **kw)
def mk(*l, **kw): return HJ('makers', '貝灰を作る会社（模式図）', labels=one(l), **kw)
def cs(*l, **kw): return HJ('castle', '白い城（模式図）', labels=one(l), **kw)
def cut(*l, **kw): return HJ('cut', '古墳の壁の断面（模式図）', labels=one(l), **kw)

TH4 = [{'k': '説 1', 'name': '米の代わりの\n海藻'}, {'k': '説 2', 'name': '石灰に\n負けない糊'}, {'k': '説 3', 'name': '土の壁が\n求めた水'}, {'k': '説 4', 'name': '城が\n広めた白'}]
def th4(kicker='なぜ海藻を混ぜたのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
N4 = ['米の代わりの海藻', '石灰に負けない糊', '土の壁が求めた水', '城が広めた白']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
STEPS = [{'label': '寝かせる', 'sub': '2年以上', 'col': '#6A4A3A'}, {'label': '煮る', 'sub': '弱火でゆっくり', 'col': '#E8823A'}, {'label': 'こす', 'sub': 'ふるいで滓を', 'col': '#B89A6A'},
         {'label': '練る', 'sub': '石灰・貝灰・すさ', 'col': '#EFEDE2'}, {'label': '塗る', 'sub': '土4層の上に2層', 'col': '#F6F3EA'}]
def steps(hi=None, **kw): return AZ('chain', '海藻の漆喰ができるまで', steps=STEPS, hi=hi, dt=.25, **kw)
ROOT = [{'label': '海辺の\n糊', 'sub': '布や紙にも', 'col': '#9A3F52'}, {'label': '壁で\n試す', 'sub': 'ある日どこかで', 'col': '#8E6A45'}, {'label': '水もち・\n負けない・安い', 'sub': '3つがそろう', 'col': '#F6F3EA'},
        {'label': '城の\n時代', 'sub': '各地へ広まる', 'col': '#E8C25A'}]
def roots(hi=None, **kw): return AZ('chain', '4つの説は手を取り合う？', steps=ROOT, hi=hi, dt=.3, **kw)
def TLX(axis, step, events, fmt, note=None, kicker='漆喰の歩み'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
AEG = ev(-3000, 'エジプト', 'ピラミッドの建設', 1); AJO = ev(-2000, '縄文の漆喰', '千葉・大膳野南貝塚', -1); AKO = ev(700, '古墳の時代', '海藻はここから？', 1); AED = ev(1700, '江戸時代', '海藻はここから？', -1)
ALLA = [AEG, AJO, AKO, AED]
def tla(*which, note=None): return TLX([-3500, 2500], 500, [hi_(e) if e in which else e for e in ALLA], 'bc', note)
B700 = ev(700, '高松塚古墳', '飛鳥時代の壁画', 1); B1200 = ev(1200, '法界寺の壁', '鎌倉時代の初め', -1); B1609 = ev(1609, '姫路城', '今の姿の大部分', 1)
B1712 = ev(1712, '和漢三才図会', '海藻の糊の記述', -1); B1974 = ev(1974, '左官技術者の研究', '昭和49年', 1); B2015 = ev(2015, '平成の修理', '真っ白な天守', -1)
ALLB = [B700, B1200, B1609, B1712, B1974, B2015]
def tlb(*which, note=None): return TLX([600, 2100], 100, [hi_(e) if e in which else e for e in ALLB], 'year', note)
JPV = {'c': [35.2, 136.0], 'w': 10}
JPW = {'c': [35.5, 134.5], 'w': 30}
HIMEJI = [34.839, 134.694]; CHIBA = [35.56, 140.18]; NARA = [34.462, 135.806]; KYOTO = [34.94, 135.81]; KOCHI = [33.56, 133.53]; NAHA = [26.21, 127.68]; HOKKAIDO = [43.06, 141.35]; TOKYO = [35.68, 139.77]
S = [
 # はじめに (1-23)
 PH('hero', text=T('白く輝く城の壁に', 'なぜ海の草が')),
 MP(JPV, '兵庫県', pins=[PL(HIMEJI, '姫路城', 1, hi=1), PL(KYOTO, '京都', 1)]),
 PH('himeji1', text=T('1609年に今の姿の大部分', '白鷺城とも呼ばれる名城')),
 CL('himeji_clip', text=T('城の壁を覆うのは', '漆喰という白い塗り材')),
 mx(3),
 mx(3, None, ('もう1つ、欠かせない材料がある', 1)),
 mx(4, 3),
 PH('world_wall', text=T('石灰の壁なら', '世界のあちこちにある')),
 PH('pyramid', text=T('およそ5000年前', 'ピラミッドの建設にも')),
 cy(1, '石を焼けば、白い壁ができる'),
 CARD('そこまでは', '多くの土地の人々が気づいていた'),
 sw(cap='日本の職人は、石灰に海藻を混ぜた'),
 pot('boil', cap='大きな釜で煮て、城の壁へ', sub='味噌汁の具にもなりそうな海の草'),
 PH('castle_wall', text=T('戦に備え、火に備える', '大切な壁')),
 CARD('そこに、なぜ', 'そんな柔らかいものを入れたのか'),
 PH('plasterer', text=T('いつ誰が思いついたのか', 'はっきりしない')),
 tla(AED, note='江戸時代の知恵だという人'),
 tla(AKO, note='古墳の時代までさかのぼるという人'),
 tla(AKO, AED, note='その差は、およそ1000年'),
 PH('hero2', text=T('今回は', '白い壁に隠された海藻の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 石に戻る粉 (24-56)
 CH('01', '石に戻る粉', '漆喰とは何か'),
 PH('plaster_wall', text=T('まず', '漆喰とは何か')),
 cy(0, ('主役は石灰', 1)),
 cy(1),
 cy(2),
 cy(2, ('これが消石灰', 1)),
 cy(2, '運動場に白い線を引いた、あの粉'),
 cy(2, 'この粉には面白い性質がある'),
 cy(3),
 cy(3, ('もとの石灰岩と同じ成分に戻る', 1)),
 cy(None),
 PH('white_wall', text=T('漆喰とは', '薄い石の膜で建物を包む技')),
 mx(2, 1, '昔は、貝殻も大切な原料'),
 PH('oyster', text=T('牡蠣などの貝を焼いた石灰', '貝灰')),
 PH('himeji2', text=T('姫路城の漆喰にも', '石の石灰と貝の石灰の両方')),
 mx(2, None, ('山のものと海のものが、1つの壁の中で', 1)),
 tr('薄くきれいに塗り広げるのは難しい'),
 wa('earth', cap='乾くと縮む', sub='放っておけば、ひびが入る'),
 tr('粘りすぎても、さらさらすぎても', sub='仕事にならない'),
 wo(None, '何を混ぜるかで、知恵を競ってきた'),
 wo(None),
 wo(0),
 wo(1),
 PH('great_wall', text=T('万里の長城の工事にも', '使われたと伝わる')),
 wo(None, '火山の土地では灰を、米の土地ではもち米を'),
 wo(None, ('その土地にあるものが、その土地の壁を支えた', 1)),
 MP(JPW, '海に囲まれた日本', pins=[PL(HIMEJI, '姫路', 1)]),
 sw(cap='答えは、磯に揺れる海藻'),
 CARD('漆喰と書くが', '漆は入っていない'),
 CARD('石灰の中国での読み方が', 'なまって、しっくいに'),
 CARD('漢字は', '後から当てたもの'),
 PH('coast', text=T('名前は大陸から届き', '中身は日本の海辺で変わった')),
 PH('kura1', text=T('この白い壁が', 'また違って見えてくる')),
 # 02 4000年前の白い床 (57-84)
 CH('02', '4000年前の白い床', 'いつから漆喰を'),
 tla(AJO, note='日本人は、いつから漆喰を'),
 MP(JPV, '千葉市', pins=[PL(CHIBA, '大膳野南貝塚', 1, hi=1), PL(TOKYO, '東京', -1)]),
 PH('jomon', text=T('縄文時代後期', '住まいの跡に残っていた漆喰')),
 tla(AJO, note='およそ4000年前'),
 CARD('国内で最も古い例として', '紹介されてきた'),
 PH('shells', text=T('貝を食べ、殻を焼き', '白い材料に変えていた人々')),
 CARD('この縄文の技がそのまま', '城の壁につながったとは言えない'),
 PH('asuka_temple', text=T('建物の壁に塗る漆喰は', '飛鳥時代に大陸から')),
 CL('temple_clip', text=T('寺を建てる技とともに', '海を渡ってきた')),
 MP(JPV, '奈良県', pins=[PL(NARA, '高松塚古墳', 1, hi=1), PL(KYOTO, '京都', 1)]),
 PH('mural', text=T('色鮮やかな女性たちの壁画を', '教科書で見たかたも')),
 cut(),
 cut(cap='白い漆喰は、絵の具を受け止める画用紙'),
 PH('hokaiji', text=T('京都の法界寺　鎌倉時代の初め', '塗られた漆喰の壁が残る')),
 PH('tennyo', text=T('天女も、およそ800年', '空を舞い続けてきた')),
 CARD('とはいえ', '漆喰は長いあいだ特別なもの'),
 PH('kiln', text=T('石や貝を焼くには', 'たくさんの薪がいる')),
 PH('rice', text=T('古い時代の漆喰には', '米の粥を糊として')),
 CARD('人が食べる米を', '壁に塗る'),
 PH('temple_wall', text=T('白い壁は', '寺や限られた人々の屋敷だけ')),
 cs(whiten=1, cap='戦国時代、城の壁が白く塗られ始める'),
 cs(whiten=1, cap='遠くからでも目立つ白い姿に'),
 PH('castle_view', text=T('見上げる人々は', '新しい時代の訪れを感じたかも')),
 PH('kura_town', text=T('江戸時代には土蔵が白く', '町にも白い壁が増える')),
 PH('edo_fire', text=T('火事の多い町では', '燃えにくい壁が頼みの綱')),
 CARD('何かが変わったのだ。'),
 sw(cap='その変わり目に、海藻の姿'),
 # 03 釜の中の海 (85-141)
 CH('03', '釜の中の海', '海藻の漆喰の作り方'),
 steps(),
 steps(),
 sw(cap='ツノマタ、ギンナンソウ'),
 sw(),
 sw(cap='冷たい海の岩場に生える', sub=''),
 CARD('採ってすぐに', '使うわけではない'),
 sw('昭和30年代まで（左官の団体の解説）', dry=1),
 steps(0),
 pot('boil'),
 pot('boil'),
 CL('fire_clip', text=T('火のそばを', '離れられない仕事')),
 pot('sieve'),
 pot('glue', cap='とろりとした汁が糊になる'),
 mx(4),
 mx(4, 2, cap='すさが、乾くときの割れを防ぐ'),
 CL('builder_clip', text=T('塗る側の', '支度も長い')),
 wl(build=1, cap='木と竹の下地に、土を塗り重ねる'),
 wl(focus='earth', cap='土だけで4層'),
 wl(focus='shikkui', cap='最後に漆喰を2層'),
 wl(thick='約45センチ', cap='天守の低い階の壁の厚さ'),
 wl(focus='shikkui', cap='だが、白い漆喰はごく薄い'),
 wl(focus='shikkui', nums=1),
 wl(focus='shikkui', cap='厚い土を、薄い石の膜が守る'),
 PH('rain', text=T('雨がしみ込めば土は崩れ', '火が回れば木は燃える')),
 tr('鏝でなでつけた、白い層'),
 tr('塗る時間も限られる'),
 tr('乾きすぎれば動かず、水が多ければ垂れる'),
 CL('sky_clip', text=T('空の色と風の強さを見て', 'その日の練り加減を変える')),
 tr('上塗りは、途中で手を止められない', seam=1),
 tr('継ぎ目は、光の当たり方が違って見える', seam=1),
 CL('plasterers_clip', text=T('何人もの職人が横に並び', '息を合わせて鏝を動かす')),
 steps(),
 PH('himeji3', text=T('どれか1つが欠けても', 'あの滑らかな白さは生まれない')),
 CARD('最初の1人は何を見て', '海藻を釜に入れようと思ったのか'),
 CARD('現代の研究は', '古い漆喰の中身にも目を向けてきた'),
 tlb(B700, note='奈良文化財研究所などが調べた'),
 cy(3, ('主な成分は、炭酸カルシウム', 1)),
 cy(3, '粉から石へ戻る変化が、しっかり進んでいた'),
 cut(cap='断面に塗り重ねの層はない'),
 cut(cap='1300年ほど前の職人の手の動き'),
 CARD('糊の正体を', '確かめようとした人もいる'),
 tlb(B1974, note='奈良の左官技術者が研究をまとめた'),
 tr('自分で練り、塗って、比べてみた'),
 PH('plasterer2', text=T('壁を塗る手を持つ人が', '古代に問いかけた')),
 CARD('その結論は', 'それまでの定説とは大きく違った'),
 po(),
 po(),
 po(cap='燃えにくさに加え', sub='嫌な匂いを吸い取る力も'),
 PH('kura_inside', text=T('蔵の中の着物や書物', '守られてきた背景には')),
 CARD('海藻が使われ始めた時期も', '科学で決められるのか'),
 CARD('話は', 'そう簡単ではない'),
 CARD('海藻や米のような材料は', '長い年月のうちに分解されやすい'),
 cut(cap='石灰は残っても、糊は姿を消す'),
 CARD('だからこそ', '決め手がなかなか見つからない'),
 th4(),
 th4(),
 # 04 米の代わりの海藻 (142-166)
 CH('04', '米の代わりの海藻', '説 1'),
 th4(hi=0),
 WK(1, '安土桃山より前の漆喰には', '米の粥などの糊が主に'),
 PH('harvest', text=T('米は食べ物であり', '年貢でもある')),
 CARD('壁に塗るほど', '余っている家は多くない'),
 PH('edo_town', text=T('江戸時代になると', '海藻を煮た汁が広まった')),
 PH('town_people', text=T('漆喰の値段は下がり', '町の人々にも手が届くように')),
 PH('wakan', text=T('江戸時代の中ごろの百科事典', '和漢三才図会')),
 PH('wakan', text=T('海藻を煮て糊とし、石灰と混ぜ', '城の高い建物の壁に塗る')),
 PH('wakan', text=T(None, 'そんな内容が記されている')),
 tlb(B1712, note='すでに知られた技だった'),
 CARD('特別な秘伝では', 'なくなっていたとも読める'),
 PH('fushin', text=T('城下町の普請場を', '思い描いてみよう')),
 PH('rice_bags', text=T('空になった米袋を前に', '親方が腕を組んでいる')),
 CARD('壁はまだ', '半分も残っている'),
 PH('beach', text=T('浜から来た男が', '乾いた海藻の束を下ろす')),
 sw(cap='煮れば糊になる、と男は言う', dry=1),
 pot('boil', cap='釜の中がゆっくりと、とろみを帯びてくる', sub='半信半疑で火にかける'),
 pot('glue', cap='糸を引く汁を、じっと見つめる'),
 WK(1, 'だが、この説にも', '弱点がある'),
 WK(1, '安いから替えたというのは', '筋が通っている'),
 WK(1, '米から海藻へ切り替わった瞬間の', '古い記録は見つかっていない'),
 tlb(B700, note='奈良時代の職人も、米の高さは知っていた'),
 CARD('それなら、なぜ', 'もっと早く替えなかったのか'),
 WK(1, '広まった理由は説明できても', '始まりまでは説明できない'),
 # 05 石灰に負けない糊 (167-192)
 CH('05', '石灰に負けない糊', '説 2'),
 th4(hi=1),
 WK(2, '海藻でなければならない', '理由があった'),
 g2(ph=1),
 g2(ph=1),
 g2(),
 g2(0),
 g2(1),
 CARD('この結果から', 'その人は大胆な推測をする'),
 tla(AKO, note='古墳の時代にはもう使われていた？'),
 tla(AKO, AED, note='江戸時代から1000年近くさかのぼる'),
 CL('winter_clip', text=T('冬の仕事場を', '思い浮かべてみたい')),
 CL('snow_clip', text=T('軒先には', '薄く氷が張っている')),
 g2(None, '老いた職人が、桶を2つ並べて弟子に見せる'),
 g2(0),
 g2(1),
 sw(cap='海のものは強いな'),
 CL('hands_clip', text=T('理屈はわからなくても', '手はその違いを覚えていく')),
 CL('sea_clip', text=T('荒い波と塩の中で', '育つ生き物')),
 sw(cap='干上がっても、次の潮でまた柔らかく'),
 sw(cap='その強さが、壁の中でも生きた？'),
 WK(2, 'だが、この説にも', '弱点がある'),
 WK(2, '実験をもとにした推測', '古墳の壁から海藻が見つかったわけではない'),
 CARD('今回調べた範囲でも', 'そうした報告には出会えなかった'),
 wo(1),
 wo(1, '煮方や混ぜ方が違えば、米が負けるとは限らない'),
 # 06 土の壁が求めた水 (193-222)
 CH('06', '土の壁が求めた水', '説 3'),
 th4(hi=2),
 wl(focus='earth', cap='日本の壁は、土でできていた'),
 WK(3, 'だから', '海藻が必要になった'),
 PH('europe', text=T('ヨーロッパの建物には', '石や煉瓦を積んだ壁が多い')),
 wa('brick'),
 wa('brick', sub='塗った石灰が急に乾くことはない'),
 wa('earth', cap='日本の土壁に水を打てば', sub='せっかくの下地が緩んでしまう'),
 wa('earth', cap='乾いた土は、水をよく吸う', sub=''),
 wa('earth', sub='水分は、あっという間に奪われる'),
 wa('earth', cap='急に乾いた漆喰は', sub='はがれや割れのもとに'),
 wa('glue', cap='塗るもののほうに', sub='水を抱え込ませるしかない'),
 wa('glue', cap='その役目を果たしたのが海藻', sub=''),
 wa('glue'),
 wa('glue', cap='一番の目的は、水もち', sub='接着ではなく'),
 wa('glue', cap='本当の仕事は、水の番人', sub=''),
 tr('鏝を何度も滑らせられる'),
 tr('薄く平らに仕上がる'),
 CL('summer_clip', text=T('夏の昼下がり', '足場の上の職人')),
 PH('castle_sun', text=T('日差しで', '土壁は熱を持っている')),
 tr('まだしっとりと光っている'),
 tr('職人は慌てない', off=2),
 tr('鏝を寝かせ、端から端へとひと息に'),
 tr('磨いたような1本の光の筋'),
 WK(3, 'だが、この説にも', '弱点がある'),
 CARD('土の壁に漆喰を塗る国は', '日本のほかにもあったはず'),
 CARD('水もちを良くする材料は', '海藻だけではない'),
 MP(JPW, '高知', pins=[PL(KOCHI, '土佐漆喰　発酵させた藁', 1, hi=1)]),
 MP(JPW, '沖縄', pins=[PL(NAHA, '沖縄の漆喰　藁・ムチ（餅）', 1, hi=1), PL(KOCHI, '高知', 1)]),
 WK(3, '働きの説明にはなっても', 'なぜ海藻だったのかまでは教えてくれない'),
 # 07 城が広めた白 (223-247)
 CH('07', '城が広めた白', '説 4'),
 th4(hi=3),
 WK(4, '城造りの波が', '海藻の漆喰を育てた'),
 PH('castles', text=T('戦国の終わりから江戸の初め', '日本中で城が次々と')),
 cs(whiten=1, cap='燃えにくい壁が、かつてないほど大量に'),
 CARD('米を煮ていては', 'とても間に合わない'),
 sw(cap='海で採れ、乾かして運べ、煮れば使える', dry=1),
 CARD('誰もが', '飛びついただろう'),
 WK(4, '海藻の糊が盛んに使われ始めたのは', '室町から戦国のころ？'),
 PH('himeji_roof', text=T('壁の内にも外にも', '瓦のつなぎ目にまで漆喰')),
 CARD('材料の確保は', '城主にとっても一大事'),
 CL('dawn_clip', text=T('普請の朝を', '思い描いてみたい')),
 pot('boil', cap='まだ暗いうちから、いくつもの釜に火が入る', sub=''),
 CL('sea2_clip', text=T('潮の香りが', '海から離れた城山に立ちこめる')),
 PH('fushin2', text=T('各地から集められた職人たち', '互いの釜をのぞき込む')),
 CARD('お前の国では', '何を混ぜる'),
 CL('craft_clip', text=T('技は', '人から人へと渡っていった')),
 CL('road_clip', text=T('工事が終われば', '職人はそれぞれの国へ')),
 PH('kura2', text=T('故郷の寺や土蔵の壁に', '城で覚えた白さがよみがえる')),
 CARD('大きな普請は', '技の学校でもあったのかもしれない'),
 WK(4, 'だが、この説にも', '弱点がある'),
 WK(4, '江戸時代より前の文書で', '海藻を壁に使うと書いたものは見つかっていない'),
 CARD('白い城と海藻を結ぶ', '直接の証しがない'),
 cs(cap='城が技を生んだのか、技が城を白くしたのか'),
 CARD('順番は', '霧の中'),
 # 08 決着はついていない (248-267)
 CH('08', '決着はついていない', '4つの説を並べて'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 roots(),
 roots(0),
 PH('cloth', text=T('布を張り', '紙を整えるのにも')),
 roots(1),
 roots(2),
 roots(3),
 roots(),
 sw(cap='最初の1人に会えたなら'),
 CARD('たまたま手元にあったから', '使ってみた、と'),
 CARD('暮らしの中の小さな思いつきは', '記録に残らないことのほうが多い'),
 tla(AKO, AED, note='古墳の時代か、江戸の時代か'),
 tla(AKO, AED, note='およそ1000年の開きは、今も埋まっていない'),
 CARD('諸説あり', 'まだ解明されていない'),
 CARD('これが今', '誠実に言えることの全て'),
 # 09 細くなる海の道 (268-328)
 CH('09', '細くなる海の道', '今も続く漆喰の仕事'),
 CL('himeji_clip2', text=T('姫路城では', '今も漆喰の仕事が続いている')),
 tlb(B2015, note='真っ白な天守に、多くの人が驚いた'),
 cs(cap='白すぎる、という声まで'),
 cs(cap='あれが、塗りたての漆喰の色'),
 cs(age=1, cap='雨風にさらされ、少しずつ灰色に'),
 cs(repaint=1, cap='だから塗り直す'),
 PH('himeji_old', text=T('今の白さは', '400年前の壁ではない')),
 cs(repaint=1, cap='人が何度も塗り継いできた白'),
 PH('himeji_walls', text=T('修理は', '天守だけで終わらない')),
 PH('castle_tiles', text=T('城には長い塀が続き', '瓦のつなぎ目にも漆喰')),
 CARD('2024年の新聞の取材', '塀の屋根に漆喰を塗る左官職人'),
 CARD('使う海藻は', '年におよそ100〜200キロ'),
 MP(JPW, '北海道', pins=[PL(HOKKAIDO, 'クロギンナンソウ', 1, hi=1), PL(HIMEJI, '姫路', -1)]),
 CARD('ところが', 'その海藻が手に入らなくなった'),
 CARD('食用に加工したほうが利益に', '壁のための海藻を作る人がいない'),
 CARD('今は', '別の産地の海藻で代えている'),
 mk(**{'from': 5}),
 CARD('変化は', '今に始まったことではない'),
 CARD('昭和30年代の終わりごろから', '化学の力で作られた糊が広まる'),
 CARD('海藻の糊も', '煮て作るものから、粉の製品へ'),
 CARD('原料には', '南米の海で採れた海藻も'),
 CARD('城の壁を支える海は', '地球の裏側までつながっていた'),
 CARD('材料だけの', '話ではない'),
 CL('town_clip', text=T('町の建物では', '水で練るだけの製品が主流')),
 steps(None),
 CARD('材料と人', 'どちらが欠けても、技は続かない'),
 CARD('城を守る業者の言葉が', '重く響く'),
 pot('boil', cap='それでも、釜の火は消えていない', sub=''),
 mx(4, 3, cap='代わりを探して、練り加減を合わせる'),
 cs(cap='材料が変わっても、城の白さは守る'),
 steps(),
 PH('fushin3', text=T('手順の骨格は', '江戸の普請場と変わらない')),
 PH('himeji4', text=T('白い城を支えるのは', '磯の海藻と、名もない職人の手')),
 PH('kura3', text=T('私たちの身の回りにも', '漆喰はひっそりと残っている')),
 CL('kura_clip', text=T('古い町を歩けば', '白い土蔵が目に入る')),
 PH('kura4', text=T('祖父母の家に', '蔵があったというかたも')),
 CARD('夏でもひんやりとした空気。'),
 PH('kura_door', text=T(None, '重い扉のきしむ音')),
 CARD('薄暗い中に漂う', '少し乾いた匂い。'),
 PH('kura5', text=T('あの壁の白さを', '子どものころは気にも留めず')),
 CARD('壁は', 'ほめられることの少ない仕事'),
 PH('castle_view2', text=T('人は城の姿を語り', '座敷の絵をほめる')),
 CARD('その後ろにある白い面を', '見つめる人は多くない'),
 cs(cap='火を防ぎ、雨から土を守ってきた壁'),
 CARD('すごいと声高に', '言う必要はないのかもしれない'),
 CARD('何も起きなかった日々こそ', '壁のよい仕事の証し'),
 mx(4, None, ('山の石と、海の貝と、磯の海藻', 1)),
 mx(4, None, cap='1つの桶で出会わせ、薄い石の膜に'),
 PH('end', text=T('名前は残らなかったが', '白さは残った')),
 th4('あなたはどの説が真実に近いと思いますか'),
 th4('あなたはどの説が真実に近いと思いますか', hi=0),
 th4('あなたはどの説が真実に近いと思いますか', hi=1),
 th4('あなたはどの説が真実に近いと思いますか', hi=2),
 th4('あなたはどの説が真実に近いと思いますか', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', '蔵のある家で育ったかた、左官の仕事に携わってこられたかた'),
 PH('end2', text=T('白い壁を見かけたら', '少し近づいて眺めてください')),
 PH('end3', text=T('その滑らかな面の奥に', '遠い海の気配が')),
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
CHK = {24: '01', 57: '02', 85: '03', 142: '04', 167: '05', 193: '06', 223: '07', 248: '08', 268: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'himeji'}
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
       'title': '姫路城の白い壁と海藻', 'title_en': 'Himeji Castle: Why Seaweed in the White Walls?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '石灰の変化・壁の断面・海藻・釜・鏝・水の動きなどの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
