#!/usr/bin/env python3
"""Scene assignment for 伊勢型紙 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (katagami is this film's addition: hole density, stencil dyeing, laminated paper, paper making,
cutting methods, silk threads, tannin, registration, the leaf legend — schematics without figures).
Owner's rule (README 映像の割合): full-screen moving footage ≥ 40 % of the runtime and never more than 20 s without moving film.
Pictures and film: public domain / CC0 only; chosen by role (roles.py)."""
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


def KG(mode, kicker=None, **kw): return {'layout': 'katagami', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def dy(step, **kw): return KG('dye', '型染め（模式図）', step=step, **kw)
def hl(**kw): return KG('holes', '錐彫りの細かさ（模式図）', **kw)
def ly(**kw): return KG('layers', '型地紙（模式図）', **kw)
def stp(hi=None, **kw): return KG('steps', '型地紙ができるまで（模式図）', hi=hi, **kw)
def cut(hi=None, **kw): return KG('cuts', '4つの彫り方（模式図）', hi=hi, **kw)
def ito(stage, **kw): return KG('ito', '糸入れ（模式図）', stage=stage, **kw)
TH4 = [{'k': '説 1', 'name': '虫が食った\n桜の葉'}, {'k': '説 2', 'name': '奈良の世の\n孫七'}, {'k': '説 3', 'name': '都から\n逃れた職人'}, {'k': '説 4', 'name': '紀州藩の\n後ろ盾'}]
def th4(kicker='型紙の技はどこから来たのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, bg=kw.pop('bg', None), **kw)
N4 = ['虫が食った桜の葉', '奈良の世の孫七', '都から逃れた職人', '紀州藩の後ろ盾']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
def TLX(axis, step, events, fmt='year', note=None, kicker='白子の型紙'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
def e(y, label, sub, side, hi=False, dy=0): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi, 'dy': dy}
TA = [e(1467, '応仁の乱', '京都', -1), e(1595, '型紙業者127人', '白子と寺家', 1, dy=10), e(1600, '関ヶ原の戦い', '', -1), e(1619, '紀州藩の領地に', '', 1, dy=-150), e(1753, '商いを許された家 130軒あまり', '', -1), e(1823, '彫る職人 200人超', '', 1)]
def tla(*hi, note=None): return TLX([1450, 1850], 50, [dict(x, hi=True) if x['y'] in hi else x for x in TA], note=note)
TB = [e(1921, '絹の網を漆で貼る', '補強の工夫', -1), e(1946, '業界が動き出す', '戦争のあと', 1), e(1955, '6人が重要無形文化財の保持者に', '', -1), e(2018, '組合の職人 14人', '平均70歳', 1)]
def tlb(*hi, note=None): return TLX([1900, 2030], 10, [dict(x, hi=True) if x['y'] in hi else x for x in TB], note=note, kicker='近代の伊勢型紙')
JPV = {'c': [35.6, 137.6], 'w': 9}
KINKI = {'c': [34.9, 136.2], 'w': 2.6}
SHIROKO = [34.823, 136.585]; KYOTO = [35.01, 135.77]; MINO = [35.55, 136.91]; EDO = [35.68, 139.77]; WAKAYAMA = [34.23, 135.17]; NARA = [34.685, 135.83]; TOHOKU = [38.27, 140.87]; ISE = [34.455, 136.725]

S = [
 # はじめに (1-26)
 CL('dye_rinse', text=T('水につけ、糊を塗り', '洗ってまた使う')),
 PH('katagami_open', text=T(None, 'なぜ紙でできているのか')),
 MP(KINKI, '三重県鈴鹿市', pins=[PL(SHIROKO, '白子', hi=True), PL(ISE, '伊勢'), PL(KYOTO, '京都')]),
 PH('katagami', text=T('伊勢型紙', '着物や浴衣の模様を染める紙の型')),
 PH('katagami2'),
 PH('katagami_light', text=T(None, '夜空の星のように')),
 CARD('その細かさが', 'ふつうではない'),
 hl(),
 hl(thumb=True),
 PH('katagami3', text=T(None, '1つでもつながれば台無し')),
 CL('dye_rinse', text=T(None, 'しかも、この紙は濡れる')),
 CL('stencil_dye', text=T(None, '湿らせて布に置き、糊を引く')),
 CARD('ふつうの紙なら', 'ふやけて破れてしまう'),
 PH('katagami4', text=T(None, '伊勢型紙は形を崩さない')),
 CL('europe', text=T(None, '海の向こうの人々も')),
 PH('japonisme', text=T('19世紀の終わり', 'ヨーロッパで集められた型紙')),
 CL('museum', text=T(None, '美術館の棚へ')),
 CARD('だが、', '不思議なことがある'),
 CL('seaside', text=T('白子は', '紙の産地ではない')),
 CL('seaside2', text=T(None, '染め物の都でもない')),
 CL('seaside', text=T(None, 'なぜ海辺の町に')),
 CARD('いつ誰が始めたのかも', 'はっきりとはわかっていない'),
 CL('craft_hands', text=T('今回は', '伊勢型紙 水に負けない紙の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 布に置く紙 (27-57)
 CH('01', '布に置く紙', '型紙は何をする道具か'),
 CL('kimono', text=T(None, '型紙は何をする道具か')),
 CL('kimono2', text=T(None, '模様の出し方は大きく2つ')),
 CL('loom', text=T('織り出す', 'と、染めて出す')),
 CL('stencil_dye', text=T(None, '型紙は「染める」ほう')),
 dy(1),
 dy(2),
 dy(2),
 dy(3),
 dy(4),
 dy(4),
 dy(5),
 dy(6),
 CL('dye_rinse'),
 CARD('穴の大きさが変われば', '模様の継ぎ目がずれる'),
 CARD('破れないことだけでは', '足りない'),
 CARD('伸びず、縮まず、', '形を保ち続ける'),
 CL('edo_people', text=T(None, '江戸の人々の装い')),
 PH('komon', text=T('江戸小紋', '遠目には無地、近づくと模様')),
 PH('kamishimo', text=T('もとは', '武士の礼服・裃の柄')),
 PH('komon2', text=T(None, '鮫の肌のような粒、細い縞')),
 CL('kimono3', text=T(None, '近くに寄った人にだけわかる')),
 PH('katagami2'),
 CL('ship', text=T(None, '海を渡った型紙')),
 PH('art_nouveau', text=T('アメリカの美術館の紹介', 'シルクスクリーンのもとに')),
 PH('katagami5', text=T('ドイツ・ドレスデン', '1万6000枚の型紙')),
 CL('museum2'),
 CARD('考えてみれば', '不思議な話だ'),
 CARD('飾るために作られた', 'ものではない'),
 PH('katagami3', text=T(None, '穴の開いた茶色い紙')),
 PH('katagami6', text=T(None, '波・桜・麻の葉')),
 # 02 127人の型屋 (58-88)
 CH('02', '127人の型屋', '白子の型紙はいつから'),
 CL('seaside2'),
 tla(1595),
 tla(1595),
 tla(1600),
 CL('village', text=T('小さな海辺の村に', '100人以上')),
 CL('village2'),
 CARD('始まりは', 'もっと古いはず'),
 CARD('室町時代の終わりには', '作られていた', '（多くの見方）'),
 PH('old_document', text=T('平安時代の初め', '型を売る者が4人（文書）')),
 PH('old_document', text=T(None, '後の時代に書かれたもの')),
 CL('edo_road', text=T('江戸時代', '型紙の商いが広がる')),
 PH('peddler', text=T(None, '荷を負って各地の染物屋へ')),
 MP(JPV, '型売りの道', pins=[PL(SHIROKO, '白子', hi=True), PL(EDO, '江戸'), PL(TOHOKU, '東北')]),
 tla(1753),
 CL('edo_road2'),
 PH('edo_town', text=T(None, '評判の柄を遠くの町へ')),
 CARD('型売りは', '模様の流行を運ぶ人でもあった'),
 CL('edo_road2', text=T(None, '旅は楽なものではない')),
 CL('mountain_road'),
 CL('shop', text=T(None, '次の注文を帳面に')),
 CL('craft_hands2'),
 CL('craft_hands2', text=T(None, '遠い町の好みが刃先を動かす')),
 CARD('作る人の数も', '多かった'),
 tla(1823),
 CL('alley', text=T(None, '路地のあちこちから刃の音')),
 CL('family_craft', text=T(None, '親が彫り、子が見て育つ')),
 CL('craft_hands3'),
 CL('village'),
 CARD('どのように', '作られていたのか'),
 CARD('工程を', '追ってみよう'),
 # 03 渋と煙に鍛えられる紙 (89-169)
 CH('03', '渋と煙に鍛えられる紙', '型地紙から彫りまで'),
 stp(0),
 CL('papermaking', text=T('和紙', '楮で漉いた薄くて強い紙')),
 MP(KINKI, '和紙の産地', pins=[PL(MINO, '美濃', hi=True), PL(SHIROKO, '白子')]),
 ly(),
 ly(),
 ly(hi=1),
 CL('papermaking2', text=T(None, '和紙には繊維の向きがある')),
 KG('swell', '濡れたとき（模式図）'),
 ly(press=True),
 ly(press=True),
 ly(press=True, ply=True),
 stp(1),
 CL('persimmon', text=T('柿渋', '青い柿をしぼり、寝かせる')),
 PH('persimmon_pic', text=T(None, '渋柿の、あの成分')),
 KG('tannin', '柿渋（模式図）', title='繊維の間にしみ込み、膜になる', sub='乾くと水に溶けにくい'),
 CL('fishing_net', text=T(None, '漁の網にも塗って守った')),
 stp(2),
 CL('drying_boards', text=T(None, '白い和紙が茶色に')),
 stp(3),
 CL('smoke', text=T('むろ', 'おがくずの煙で1週間')),
 CL('smoke', text=T(None, '伸び縮みがさらに少なく')),
 CARD('それで終わりでは', 'ない'),
 stp(4),
 stp(days=True),
 stp(5),
 CL('craft_hands', text=T(None, 'ここからは彫る職人の仕事')),
 cut(),
 cut(0),
 cut(1),
 cut(1, stack=True),
 cut(2),
 CL('blacksmith', text=T(None, '刃は職人が自分で作る')),
 CL('blacksmith'),
 CARD('良い道具が作れなければ', '良い模様も彫れない'),
 cut(3),
 KG('shima', '縞彫り（模式図）'),
 KG('shima', '縞彫り（模式図）', **{'pass': 1}),
 KG('shima', '縞彫り（模式図）', **{'pass': 1}),
 CL('craft_hands4', text=T(None, '息を止め、体ごと手前へ引く')),
 CARD('何日もかけた仕事が', '最後の1本で', '台無しになることもある'),
 CL('craft_hands3', text=T(None, '錐彫りの手元')),
 CL('craft_hands3'),
 hl(sub='目と指の感覚だけが頼り'),
 hl(),
 CL('craft_hands4'),
 PH('katagami4'),
 CARD('急いでも、休みすぎても', '粒の調子は乱れる'),
 ito(1),
 ito(2),
 ito(3),
 ito(4),
 tlb(1921),
 PH('katagami6', text=T(None, '細かな柄を長く使うための工夫')),
 CL('papermaking2', text=T(None, '紙を漉く人、渋を引く人')),
 CL('craft_hands', text=T(None, '彫る人、糸を入れる人')),
 CARD('1枚の型紙には', 'いくつもの手が重なっている'),
 CARD('最初に紙へ穴を開けようと', '考えたのは誰だったのか'),
 CARD('その前に', 'この紙の強さを今の目で'),
 KG('tannin', 'タンニン（模式図）', title='植物の渋に含まれるタンニン', sub='お茶の渋みと同じ仲間'),
 CL('tea', text=T(None, 'お茶の渋みと同じ仲間')),
 KG('tannin', 'タンニン（模式図）'),
 KG('tannin', 'タンニン（模式図）'),
 KG('tannin', 'タンニン（模式図）', title='紙に塗って乾かすと', sub='水に強い膜ができる'),
 CL('lab', text=T(None, 'まだわからないことも多い')),
 CL('lab'),
 CL('smoke', text=T(None, '煙でいぶす工程にも歴史')),
 CARD('むろで煙を当てる方法は', '明治の初めごろから'),
 CARD('それまでは', '半年ほどかけて自然に枯らした'),
 CARD('紙は', '育つのを待つものだった'),
 PH('katagami5', text=T(None, '彫りの跡を見ても')),
 KG('hoshi', '型送り（模式図）'),
 KG('hoshi', '型送り（模式図）'),
 KG('hoshi', '型送り（模式図）'),
 CL('stencil_dye', text=T(None, '使う人の手元まで考え抜く')),
 CARD('強さの理由は', '少しずつ見えてきた'),
 CARD('ところが、', '始まりだけは見えてこない'),
 PH('katagami_worn', text=T(None, '紙の道具は使えばすり切れる')),
 CARD('古い型紙は残りにくく', '確かな文書もない'),
 CARD('残されたのは', 'いくつもの言い伝えと説'),
 th4(),
 # 04 虫が食った桜の葉 (170-191)
 CH('04', '虫が食った桜の葉', '説 1'),
 th4(hi=0),
 CL('temple', text=T('寺家', '子安観音')),
 CL('cherry', text=T('不断桜', '境内の不思議な桜')),
 CL('cherry2', text=T(None, 'ほかの季節にも花をつける')),
 CL('leaves', text=T('久太夫', '桜の落ち葉を拾う')),
 KG('leaf', '言い伝え（模式図）'),
 KG('leaf', '言い伝え（模式図）', paper=True),
 KG('leaf', '言い伝え（模式図）', paper=True),
 CL('temple2', text=T(None, '寺の和尚が思いついたという話も')),
 CL('temple2', text=T(None, '朝の境内')),
 CL('leaves'),
 CL('sunlight'),
 CL('sunlight'),
 CL('leaves'),
 CL('cherry', text=T(None, '桜は今も寺にある')),
 CARD('土地の人が語り継いできた', '美しい物語'),
 WK(1, 'だが、この説にも', '弱点がある'),
 WK(1, '伝説であって', '裏づけとなる古い文書がない'),
 WK(1, '人の名前も立場も', '資料によって違う'),
 CL('leaves', text=T(None, '虫食いの葉はどこにでも')),
 WK(1, 'なぜ白子だったのか', '葉は答えてくれない'),
 # 05 奈良の世の孫七 (192-211)
 CH('05', '奈良の世の孫七', '説 2'),
 th4(hi=1),
 CARD('孫七という人物が', '型紙を作り始めた', '（言い伝え）'),
 CL('nara', text=T('奈良時代の都', '布に模様をつける技')),
 PH('nara_textile', text=T(None, '板に彫って布を挟む（夾纈）')),
 PH('nara_textile2', text=T(None, '蝋を塗って染める（臈纈）')),
 CL('nara2', text=T(None, '正倉院に残る色鮮やかな布')),
 CARD('紙に模様を彫ろうとした人が', 'いても不思議はない'),
 CARD('平安時代の終わりには', '型紙で染めたと見られる品も'),
 CARD('紙の型が古くからあったこと自体は', '十分に考えられる'),
 CL('craft_hands2', text=T(None, '薄暗い板の間で')),
 CARD('紙は貴重だ。'),
 CARD('失敗すれば次はない。'),
 dy(3),
 PH('flower_pattern', text=T(None, '白い花が1つ')),
 dy(4),
 WK(2, 'だが、この説にも', '弱点がある'),
 WK(2, '孫七の名は言い伝えだけ', '確かな史料は見つかっていない'),
 WK(2, '古い時代の白子に', '型を作る人がいたかも疑わしい'),
 WK(2, '奈良の布と江戸の型紙をつなぐ', '長い空白が埋まらない'),
 # 06 都から逃れた職人 (212-232)
 CH('06', '都から逃れた職人', '説 3'),
 th4(hi=2),
 PH('onin', text=T('1467年', '応仁の乱')),
 CL('fire', text=T(None, '町は焼け、職人が都を離れる')),
 MP(KINKI, '京都から伊勢の海へ', pins=[PL(KYOTO, '京都'), PL(SHIROKO, '白子', hi=True)]),
 CL('port', text=T(None, '白子は港のある町')),
 CL('boat', text=T(None, '峠を越え、船で東へ')),
 CL('seaside'),
 tla(1467, 1595),
 CL('beach_dusk'),
 CL('craft_hands4', text=T(None, '使い慣れた小刀が数本')),
 CL('craft_hands2'),
 PH('chidori', text=T(None, '千鳥の群れ')),
 CL('children'),
 CL('boat'),
 WK(3, 'だが、この説にも', '弱点がある'),
 CL('loom', text=T(None, '当時の模様は織り出すものが中心')),
 CARD('型で染める場合も', '木の型が主だった'),
 WK(3, '都に型紙を彫る職人が', '大勢いたという証しがない'),
 WK(3, '実証は難しい', '（研究をまとめた資料）'),
 WK(3, '逃れてきた人の名も', 'たどった道もわからない'),
 # 07 殿様の通行手形 (233-256)
 CH('07', '殿様の通行手形', '説 4'),
 th4(hi=3),
 CARD('藩の後ろ盾が', '型紙の里を育てた'),
 tla(1619),
 PH('kishu', text=T('紀州藩', '徳川の御三家の1つ')),
 CL('castle', text=T(None, '藩は型紙の商いを手厚く守った')),
 PH('tegata', text=T(None, '藩の印の入った札や手形')),
 PH('sekisho', text=T(None, '関所を越えて遠い国へ')),
 CARD('荷を運ぶ費用が', 'ふつうの半分ほど'),
 KG('cycle', '説4の考え方（模式図）', hi=0),
 KG('cycle', '説4の考え方（模式図）', hi=2),
 KG('cycle', '説4の考え方（模式図）', hi=3),
 CARD('紙も染め物も持たない町が', '型紙の里になれた理由'),
 CL('snow_road', text=T(None, '雪の残る峠道')),
 CL('shop'),
 PH('katagami_light'),
 CARD('今年の江戸は', 'この柄です'),
 CL('shop2'),
 WK(4, 'だが、この説にも', '弱点がある'),
 CARD('先ほどの記録を', '思い出してみたい'),
 tla(1595),
 tla(1595, 1619),
 CARD('藩の守りは', '町を大きくした'),
 CARD('最初の種をまいたのは', '別の誰かだったはず'),
 # 08 決着はついていない (257-271)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 CARD('どれか1つでは', 'ないのかもしれない'),
 th4(hi=[1, 2]),
 th4(hi=[2, 3]),
 KG('leaf', '言い伝え（模式図）'),
 CL('craft_hands3'),
 CL('stencil_dye', text=T(None, '布を染めるための陰の道具')),
 CL('kimono3'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、誠実に言えることの全てである。'),
 # 09 途切れかけた里 (272-323)
 CH('09', '途切れかけた里', '戦争から今へ'),
 CARD('伊勢型紙は', '一度途切れかけている'),
 CL('war', text=T('昭和の戦争のころ', '着物を染めるゆとりが失われる')),
 CL('war2', text=T(None, '業者はほとんどいなくなった')),
 CL('craft_hands2'),
 CL('postwar', text=T(None, '人々はまた模様のある布を求めた')),
 tlb(1946),
 tlb(1955),
 CARD('陰の道具を作ってきた人の名が', '初めて広く知られた'),
 PH('katagami2', text=T(None, '型紙のほとんどがこの町で')),
 CARD('少なくとも', '9割以上'),
 CARD('しかし、', '担い手は多くない'),
 tlb(2018),
 CL('modern_street', text=T(None, '着物を着る人が減る')),
 CL('seaside2'),
 CARD('彫る人だけの', '問題ではない'),
 CL('persimmon', text=T(None, '柿渋を引く人がいなければ')),
 CL('papermaking', text=T(None, '紙を漉く人、鋼を扱う人')),
 CARD('どこか1つの手が止まれば', '型紙は生まれない'),
 CARD('それでも、', '紙に向かう人は途絶えていない'),
 CL('apprentice', text=T(None, '保存会と若い彫り手')),
 PH('katagami6', text=T(None, '着物のほかにも')),
 CL('lantern', text=T(None, '明かりの笠に影の模様')),
 PH('katagami5'),
 CL('shoji'),
 PH('katagami_light', text=T(None, '布に置く穴が、光を通す')),
 ly(press=True),
 CL('craft_hands4'),
 CL('craft_hands'),
 CL('kimono2'),
 CL('festival', text=T(None, '夏祭りの浴衣')),
 PH('haori'),
 CL('kimono3'),
 PH('komon2'),
 CL('craft_hands3'),
 CL('stencil_dye'),
 CARD('すごいと声高に言う', '必要はない'),
 PH('katagami3'),
 CL('kimono'),
 CL('smoke'),
 CARD('手元の弱いものを', '強く育てた人々'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('着物や染め物のお仕事のお話も', '鈴鹿にゆかりのあるかたのお話も'),
 CL('kimono2'),
 PH('katagami_light'),
 COMMENT('高評価とチャンネル登録を', 'していただけると、次の物語をつむぐ力になります'),
 CARD('それではまた、', '次の謎でお会いしましょう。'),
]


# roles → pictures and film clips actually found (public domain / CC0); see SOURCES.jsonl
R = {}
STAMP = {}
EXTRA = {}
XTEXT = {}
BGCLIP = {}
CHBG = {}
OFFS = {}
RP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'roles.py')
if os.path.exists(RP): exec(open(RP, encoding='utf-8').read())
# a role may list several clips/pictures: each new run of the role takes the next one (and a later start), so reuse does not repeat
_USE = {}
def pick(role, adv=False):
    k = R.get(role, role)
    if isinstance(k, list):
        n = _USE.get(role, 0) - (0 if adv else 1); k = k[max(n, 0) % len(k)]
    seen = set()
    while k in R and R[k] != k and k not in seen and not isinstance(R[k], list): seen.add(k); k = R[k]
    return k
_prev = None
for _s in S:
    _r = _s.get('_clip') or _s.get('_role')
    if _r and _r != _prev: _USE[_r] = _USE.get(_r, 0) + 1; _s['_n'] = _USE[_r]
    _prev = _r
def pick_at(s, role):
    k = R.get(role, role)
    if isinstance(k, list): k = k[(s.get('_n', 1) - 1) % len(k)]
    seen = set()
    while k in R and R[k] != k and k not in seen and not isinstance(R[k], list): seen.add(k); k = R[k]
    return k
for n, role in EXTRA.items():
    c = S[n - 1]
    if '_role' in c: c['_role'] = role; continue
    if '_clip' in c: continue
    assert c['layout'] == 'card', (n, c['layout']); ls = [l if isinstance(l, str) else l[0] for l in c['lines']]
    S[n - 1] = PH(role, text=T(*XTEXT[n]) if n in XTEXT else T(*ls[:2]) if len(ls) > 1 else T(None, ls[0]))
miss = []
_run = {}
for i, s in enumerate(S):
    if '_n' in s: _run[s.get('_clip') or s.get('_role')] = s.pop('_n')
    for _r in (s.get('_clip'), s.get('_role')):
        if _r: s['_n'] = _run.get(_r, 1)
    if '_role' in s:
        role = s.pop('_role'); k = pick_at(s, role); s.pop('_n', None); z0, z1 = s.pop('z0'), s.pop('z1')
        if k in A: S[i] = PF(k, z0, z1, stamp=STAMP.get(k), **s)
        elif 'clip:' + k in A: S[i] = CLIP(k, stamp=STAMP.get(k), **s)   # a picture role filled by moving film
        else: miss.append((i + 1, role)); S[i] = CARD(*(s.get('text', {}).get(f) for f in ('kicker', 'title') if s.get('text', {}).get(f)), '（写真）', bg=None)
    elif '_clip' in s:
        role = s.pop('_clip'); k = pick_at(s, role); n = s.pop('_n', 1)
        if role in OFFS and 'start' not in s or s.get('start') == 0: s['start'] = OFFS.get(role, [0])[(n - 1) % len(OFFS.get(role, [0]))]
        if 'clip:' + k in A: S[i] = CLIP(k, stamp=STAMP.get(k), **s)
        else: miss.append((i + 1, 'clip ' + role)); S[i] = CARD(*(s.get('text', {}).get(f) for f in ('kicker', 'title') if s.get('text', {}).get(f)), '（映像）')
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
CHK = {27: '01', 58: '02', 89: '03', 170: '04', 192: '05', 212: '06', 233: '07', 257: '08', 272: '09'}
for n, num in CHK.items(): assert S[n - 1].get('num') == num, (n, num, S[n - 1])

for s in S:
    if s.get('layout') == 'comment' and not s.get('bg') and 'clip:' + pick('comment_bg') in A: s['bg'] = {'clip': pick('comment_bg'), 'a': .3}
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
ALWAYS = {'timeline', 'bars', 'katagami'}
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
       'title': '伊勢型紙 水に負けない紙の謎', 'title_en': 'Ise Katagami: The Paper That Water Cannot Beat', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　伊勢形紙協同組合の年表、研究資料ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '型染め・型地紙・彫り方・糸入れ・タンニン・型送りなどの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、寸法の一部は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
