#!/usr/bin/env python3
"""Scene assignment for 阿波藍 ジャパンブルーの謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(aizome is this film's addition: the indigo plant, the すくも pile, the vat and colour swatches as schematics, not photographs).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art (ukiyo-e, textiles, and Stillfried & Co.'s album of 1870s photographs).
Wikimedia Commons still refused downloads from this environment on 2026-12-03. Owner's notes (2026-11-28): brighter picture,
pictures that match each sentence, more photos and footage. The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon): GSI place-name search (msearch.gsi.go.jp), town halls; Shimoikeyama itself is not marked (see FACTS.md)
TOKUSHIMA = [34.07, 134.55]; KAMIITA = [34.1214, 134.405]; AIZUMI = [34.1266, 134.4951]; YOSHINO = [34.08, 134.40]
TENRI = [34.5655, 135.8445]; SHOSOIN = [34.6918, 135.8368]; DAIBUTSU = [34.6890, 135.8398]
OSAKA = [34.69, 135.50]; EDO = [35.68, 139.77]; KYOTO = [35.01, 135.77]; NAGOYA = [35.18, 136.90]; SENDAI = [38.27, 140.87]
KANAZAWA = [36.56, 136.65]; HIROSHIMA = [34.39, 132.46]; FUKUOKA = [33.59, 130.40]; TONE = [35.95, 140.2]; CHIKUGO = [33.32, 130.55]
GSI_KEYS = ('shimoike_z16', 'shosoin_z17', 'yoshino_z12', 'kamiita_z15', 'aizumi_z14')
JA = {'Utagawa Hiroshige': '歌川広重', 'Kitagawa Utamaro': '喜多川歌麿', 'Katsushika Hokusai': '葛飾北斎', 'Raimund von Stillfried': 'シュティルフリート'}
PHOTO = {}
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if not r['source'].startswith('GSI'):
        c = r['credit']
        for en, ja in JA.items(): c = c.replace(en, ja)
        c = re.sub(r'(Unknown|Unidentified)[^・]*・', '', c)
        PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c
A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'
JAPAN = {'c': [36.2, 136.0], 'w': 21}; SHIKOKU = {'c': [33.9, 134.2], 'w': 6.5}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), fb=None, **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), 'fb': fb, **kw}
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def BARS(kicker, items, bg=None, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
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

# colours of the schematics (illustrative, not measured)
GREEN, OLIVE, SUKUMO, BLUE, YG, GREY, WATER = '#6E9E52', '#7C7A40', '#2E2A22', '#2E4880', '#BEBA54', '#9A948A', '#7FA6B8'
KCAM = [34.103, 134.405]   # camera for the Kamiita aerial: south of the town, clear of the mismatched mountain tiles
BG_YOSHINO = B('yoshino_z12', YOSHINO, 50000); BG_KONYA = B('konya', None, 1600, .3); BG_KAMIITA = B('kamiita_z15', KCAM, 5000)
ST_KONYA = '歌川広重「神田紺屋町」1857年'; ST_ALBUM = '1870年代の写真'
def KONYA(y0, y1, **kw): return P('konya', [818, y0, 0], (1600, 1600), to=[818, y1, 0], stamp=ST_KONYA, **kw)
TH4 = [{'k': '説 1', 'name': '酒と味噌の\n知恵'}, {'k': '説 2', 'name': '暴れ川の\n贈り物'}, {'k': '説 3', 'name': '木綿と\n紺屋'}, {'k': '説 4', 'name': '暮らしに\n役立つ青'}]
def th4(kicker='4つの説', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
FERM = [{'k': '米', 'name': '酒'}, {'k': '大豆', 'name': '味噌\n醤油'}, {'k': '草 · 落ち葉', 'name': '堆肥'}, {'k': '葉藍', 'name': 'すくも'}]
def ferm(n, hi=None): return THEO('発酵の技', FERM, hide=list(range(n, 4)), hi=hi)
STRIPE = [{'label': '青', 'col': '#2F4F86', 'sub': '藍'}, {'label': '黄緑', 'col': '#8A9A50'}, {'label': '茶', 'col': '#7A5636'}]
def era(ev=(), **kw): return TL('藍の青の歩み', [200, 2100], 100, [{'y': 275, 'label': '下池山古墳の布', 'sub': '3世紀後半', 'side': 1}, {'y': 752, 'label': '大仏の開眼', 'sub': '752年', 'side': -1},
                                                                  {'y': 1585, 'label': '蜂須賀家政', 'sub': '1585年', 'side': 1}, {'y': 1903, 'label': '阿波藍の頂点', 'sub': '1903年', 'side': -1}, *ev], **kw)
def awa(ev=(), spans=(), **kw): return TL('阿波藍の歩み', [1300, 1950], 50, [{'y': 1585, 'label': '蜂須賀家政が阿波へ', 'sub': '1585年', 'side': 1, 'hi': not spans}, *ev],
                                          spans=[{'from': 1336, 'to': 1573, 'label': '室町時代 · 藍作りがすでに'}, *spans], **kw)
def pile(**kw): return AZ('pile', kw.pop('kicker', '寝せ込みと切り返し（模式図）'), **kw)
def vat(**kw): return AZ('vat', kw.pop('kicker', '藍建て（模式図）'), **kw)
ADDS = [{'label': 'すくも', 'sub': '阿波の藍師から'}, {'label': '灰汁', 'sub': '木の灰からとる'}, {'label': '石灰', 'sub': '貝殻を焼いて作る'}, {'label': 'ふすま', 'sub': '小麦の皮'}]
def adds(n, hi=None): return [dict(a, hi=i == hi) for i, a in enumerate(ADDS[:n])]
DIP = lambda t0=99, **kw: {'t0': t0, 't1': t0 + 2.4, 'labels': ['黄みがかった緑', '空気に触れて青へ'], **kw}
def to_japan(label, t=.2, **kw): return MAP(JAPAN, places=[PL(TOKUSHIMA, '阿波（徳島）', -1, col='gold')], routes=[RT(TOKUSHIMA, p, None, col='gold', dashed=1, t=t + i * .15, wd=3) for i, p in enumerate([OSAKA, KYOTO, NAGOYA, EDO, SENDAI, KANAZAWA, HIROSHIMA, FUKUOKA])],
                                       names=[{'at': [34.95, 135.0], 'label': '大坂', 'c': 'text'}, {'at': [35.95, 139.75], 'label': '江戸', 'c': 'text'}], note=label, **kw)
KASURI = '型染見本帖（1680年ごろ）'

S = [
 # はじめに (1-19)
 AZ('plant', '蓼藍（模式図）', labels=[LB('緑の葉', 1360, 420, '絞っても、青い汁は1滴も出ない', from_=None)]),
 KONYA(500, 1900, text=T('江戸の町', '町じゅうを青く')),
 P('st_yoko1', text=T('明治の初め · 1870年代', '日本へ招かれた英国の化学者'), stamp=ST_ALBUM),
 CARD('アトキンソン', kicker='英国の化学者', sub='東京の学校で化学を教えた'),
 P('katazome', text=T('この国の染め物を', '熱心に調べた'), stamp=KASURI),
 P('st_men', stamp='手彩色の写真 · 1870年代', text=T('町を行き交う人々の着物', '同じ深い青')),
 CARD('ジャパンブルー', kicker='藍について書いた文章の中で', sub='その色を、そう呼んだとされている', bg=BG_KONYA),
 AZ('shades', '日本の青', items=[{'label': 'ジャパンブルー', 'col': '#22406A', 'hi': True}]),
 CARD('国の名が、', 'そのまま色の名に。'),
 AZ('plant', '蓼藍（模式図）', labels=[LB('藍は、日本で', 1360, 420, '生まれた植物ではない')]),
 THEO('藍で青を染める技', [{'k': '世界の各地', 'name': 'インド'}, {'k': '世界の各地', 'name': '中国'}, {'k': '世界の各地', 'name': 'ヨーロッパ'}]),
 CARD('なぜ日本だけが、', '青の国と呼ばれたのか。'),
 AZ('chain', '青が現れるまで（模式図）', steps=[{'label': '葉を乾かす', 'col': OLIVE}, {'label': '水を打つ', 'col': WATER}, {'label': '100日ほど\n発酵', 'col': SUKUMO}, {'label': 'ようやく青', 'col': BLUE}], hi=3),
 CARD('誰が、この手順に', 'たどり着いたのか。'),
 P('st_street1', stamp='神奈川 · ' + ST_ALBUM, text=T('そしてなぜ', '庶民の暮らしまで青く')),
 MAP(JAPAN, places=[PL(TOKUSHIMA, '徳島県', -1, col='gold', sub='阿波藍')], note='手がかりは徳島の阿波藍'),
 P('yoshino_z12', YOSHINO, (56000, 44000), text=T('徳島 · 吉野川', '阿波藍のふるさと')),
 P('yoshino_z12', YOSHINO, (44000, 36000)),
 CARD('気に入っていただけましたら、', 'チャンネル登録をお願いします。', bg=BG_YOSHINO),
 # 01 ジャパンブルーという言葉 (20-49)
 CH('01', 'ジャパンブルーという言葉', 'まず、藍とは何か', BG_KONYA),
 AZ('plant', '蓼藍（模式図）', labels=[LB('蓼藍', 1360, 420, 'タデの仲間の草', hi=1)]),
 AZ('plant', '蓼藍（模式図）', flower=1, ruler='人の腰ほど', labels=[LB('秋に', 380, 330, '赤く小さな花', al='left')]),
 AZ('plant', '蓼藍（模式図）', labels=[LB('ごく普通の', 1360, 420, '緑の草')]),
 AZ('chain', '葉をもんでみると', steps=[{'label': '葉をちぎって\nもむ', 'col': GREEN}, {'label': '指は\n緑に染まる', 'col': GREEN}]),
 AZ('chain', '葉をもんでみると', steps=[{'label': '葉をちぎって\nもむ', 'col': GREEN}, {'label': '指は\n緑に染まる', 'col': GREEN}], note='青い色は、どこにも見えない'),
 AZ('chain', '葉の中の青のもと（模式図）', steps=[{'label': '青のもと', 'col': '#9EC28A', 'sub': '葉の中にひそむ'}]),
 AZ('chain', '葉の中の青のもと（模式図）', steps=[{'label': '青のもと', 'col': '#9EC28A', 'sub': '葉の中にひそむ'}, {'label': 'インジゴ', 'col': BLUE, 'sub': '青い色素'}], arrows=['傷つく · 発酵'], hi=1),
 AZ('chain', '葉の中の青のもと（模式図）', steps=[{'label': '青のもと', 'col': '#9EC28A', 'sub': '葉の中にひそむ'}, {'label': 'インジゴ', 'col': BLUE, 'sub': 'ひとつ厄介な性質'}], arrows=['傷つく · 発酵'], hi=1),
 CARD('水に、', 'まったく溶けない。', kicker='インジゴの性質'),
 CARD('水に溶けない色は、', '糸の奥までしみこまない。'),
 AZ('chain', '青い粉を水に混ぜても', steps=[{'label': '青い粉を\n水に混ぜる', 'col': BLUE}, {'label': '布を\nひたす', 'col': '#E8E0D2'}, {'label': '表面に\n乗るだけ', 'col': '#8FA8C8'}, {'label': '洗えば\n落ちる', 'col': '#E8E0D2'}], hi=3),
 AZ('chain', '藍で染めるには', steps=[{'label': '溶けない青', 'col': BLUE}, {'label': '水に溶ける\n形に', 'col': YG}, {'label': '布に\nしみこませる', 'col': YG}, {'label': 'もう一度\n青に戻す', 'col': BLUE}], hi=1),
 AZ('chain', '藍で染めるには', steps=[{'label': '溶けない青', 'col': BLUE}, {'label': '水に溶ける\n形に', 'col': YG}, {'label': '布に\nしみこませる', 'col': YG}, {'label': 'もう一度\n青に戻す', 'col': BLUE}], hi=[2, 3]),
 P('weaving', [792, 1000, 0], (1500, 1500), to=[792, 1500, 0], stamp='喜多川歌麿 · 1800年ごろ', text=T('薬品も顕微鏡もなく', '乗り越えた人々')),
 THEO('青を染める道', [{'k': 'ヨーロッパ', 'name': '大青'}, {'k': 'インド', 'name': 'インドの藍'}, {'k': '日本', 'name': '蓼藍'}]),
 P('unicorn', stamp='タペストリー · 1500年ごろ', text=T('ヨーロッパ', '大青という別の草から')),
 P('india_resist', [728, 700, 0], (1400, 1400), to=[728, 1200, 0], stamp='インドの藍染め · 18世紀', text=T('インドの藍', '海を越えて運ばれた')),
 P('india_resist', [728, 1200, 0], (1400, 1300), to=[728, 1300, 0], stamp='インドの藍染め · 18世紀', text=T('インド', '古くからの藍の国')),
 THEO('どの土地の人々も', [{'k': 'ヨーロッパ', 'name': '大青', 'sub': '水に溶けない青'}, {'k': 'インド', 'name': 'インドの藍', 'sub': '水に溶けない青'}, {'k': '日本', 'name': '蓼藍', 'sub': '水に溶けない青'}]),
 AZ('chain', '日本の藍師のやり方', steps=[{'label': '葉を一度\n眠らせる', 'col': GREEN}, {'label': 'すくも', 'col': SUKUMO, 'sub': 'この形で蓄える'}], arrows=['発酵'], hi=1),
 P('st_women', stamp='手彩色の写真 · 1870年代', text=T('明治の日本', '外国人が何度も書き残した青')),
 P('st_yoko1', text=T('1890年 · 横浜', 'のちの小泉八雲'), stamp=ST_ALBUM),
 P('noren_wave', stamp='のれん · 19世紀', text=T('最初の日の印象', '青いのれんを下げた小さな店')),
 MAP({'c': [38.6, 138.6], 'w': 15}, regions=[{'at': [39.6, 140.7], 'rx': 2.0, 'ry': 2.6, 'label': '東北', 'col': 'teal'}], note='バードの記録 · 庶民の着物はほとんどが紺色'),
 P('kimono_sum', stamp='夏の着物 · 19世紀', text=T('旅人の目に映った日本', '青い国')),
 CARD('この呼び名は、', '今も生きている。'),
 CARD('東京2020大会のエンブレム', kicker='市松模様 · 藍色', sub='江戸時代に流行した市松模様を、日本の伝統色である藍色で', fs=72),
 TL('ジャパンブルー', [1860, 2030], 10, [{'y': 1875, 'label': '英国の化学者', 'sub': '1870年代', 'side': 1}, {'y': 2021, 'label': '東京2020大会', 'sub': '世界に向けた日本の顔', 'side': -1, 'hi': True}], spans=[{'from': 1875, 'to': 2021, 'label': '140年あまり'}]),
 CARD('この青は、', 'いつから日本に？'),
 # 02 古墳に残る青 (50-75)
 CH('02', '古墳に残る青', '奈良県天理市 · 下池山古墳', B('shimoike_z16', TENRI, 2600)),
 P('shimoike_z16', TENRI, (2800, 2400), text=T('奈良県天理市（空中写真）', '3世紀後半ごろの大きな古墳')),
 P('mirror', stamp='参考 · 古墳時代の鏡', text=T('鏡を納めた小さな石の部屋', '縞模様の織物')),
 AZ('shades', '縞の色（模式図 · 色は目安）', items=STRIPE),
 AZ('shades', '縞の色（模式図 · 色は目安）', items=[dict(STRIPE[0], hi=True, sub='藍で染めた'), STRIPE[1], STRIPE[2]], note='分析の結果、青は藍で染めたもの'),
 CARD('日本列島で確かめられた', '最古級の藍染め。', bg=B('shimoike_z16', TENRI, 2600)),
 TL('藍の青の歩み', [200, 800], 50, [{'y': 275, 'label': '下池山古墳の縞の布', 'sub': '約1700年以上前', 'side': 1, 'hi': True}]),
 TL('藍の青の歩み', [200, 800], 50, [{'y': 275, 'label': '下池山古墳の縞の布', 'sub': '約1700年以上前', 'side': 1, 'hi': True}, {'y': 720, 'label': '日本書紀', 'sub': '720年', 'side': -1}], spans=[{'from': 275, 'to': 720, 'label': '400年以上'}]),
 TL('藍の青の歩み', [200, 800], 50, [{'y': 275, 'label': '下池山古墳の縞の布', 'sub': '文字の記録が広まる前', 'side': 1, 'hi': True}, {'y': 720, 'label': '日本書紀', 'sub': '720年', 'side': -1}], spans=[{'from': 275, 'to': 720, 'label': '400年以上'}]),
 P('shosoin_z17', SHOSOIN, (1400, 1300), text=T('時代が下ると', '藍はさらに身近に')),
 P('shosoin_z17', SHOSOIN, (1300, 1100), rings=[{'at': SHOSOIN, 'r': 46, 'label': '正倉院', 'side': -1, 'col': 'gold'}], text=T('奈良 · 正倉院', '藍で染めた糸や布')),
 P('shosoin_z17', DAIBUTSU, (1200, 1000), rings=[{'at': DAIBUTSU, 'r': 60, 'label': '東大寺大仏殿', 'side': 1, 'col': 'gold'}], text=T('752年 · 大仏の開眼', '長い紐にも藍の色')),
 CARD('1200年以上たっても、', '色を残す青。', bg=B('shosoin_z17', SHOSOIN, 1300)),
 CARD('衣の色の決まりにも、', '藍で染める青の名。', kicker='都の役人'),
 AZ('shades', '縹（はなだ）· 色は目安', items=[{'label': '深い縹', 'col': '#25436E'}, {'label': '浅い縹', 'col': '#7FA6CC'}]),
 AZ('shades', '縹（はなだ）· 色は目安', items=[{'label': '深い縹', 'col': '#25436E'}, {'label': '浅い縹', 'col': '#7FA6CC'}], note='縹とは、藍で染めた青のこと'),
 AZ('shades', '縹（はなだ）· 色は目安', items=[{'label': '深い縹', 'col': '#25436E', 'hi': True}, {'label': '浅い縹', 'col': '#7FA6CC'}], note='色の濃さで身分を分けた'),
 CARD('この頃の青は、', 'まだ一部の人々のもの。'),
 CARD('藍は貴重で、', '手間もかかった。'),
 CARD('青が庶民に届くには、', 'もうひとつの大きな流れ。'),
 MAP(SHIKOKU, places=[PL(TOKUSHIMA, '徳島', -1, col='gold', sub='昔の阿波の国')], note='四国'),
 P('yoshino_z12', YOSHINO, (52000, 40000), text=T('徳島を東西に流れる吉野川', '室町時代には藍作り')),
 awa(),
 awa(spans=[{'from': 1603, 'to': 1868, 'label': '江戸時代 · 日本一の藍の産地'}]),
 to_japan('大坂をはじめ全国の市場へ · 高い値で取引されたという'),
 P('aizumi_z14', AIZUMI, (12000, 10000), text=T('阿波藍は', 'どう作られていたのか')),
 # 03 100日眠る葉 (76-117)
 CH('03', '100日眠る葉', '藍師の仕事', BG_KAMIITA),
 ROWS('藍の一年', [('春', '種をまく'), ('芽が出たら', '苗を畑に植え替える'), ('夏の盛り', '葉が茂ると刈り取る', True)]),
 ROWS('藍の一年', [('春', '種をまく'), ('芽が出たら', '苗を畑に植え替える'), ('夏の盛り', '葉が茂ると刈り取る'), ('夏の終わり', '伸びた葉をもう一度刈る', True)]),
 ROWS('藍の一年', [('春', '種をまく'), ('芽が出たら', '苗を畑に植え替える'), ('夏の盛り', '1番刈り', True), ('夏の終わり', '2番刈り', True)]),
 AZ('chain', '葉藍ができるまで', steps=[{'label': '細かく\n刻む', 'col': GREEN}, {'label': '葉と茎を\nより分ける', 'col': GREEN}, {'label': '天日で\n乾かす', 'col': OLIVE}, {'label': '葉藍', 'col': '#5E5A30'}], hi=[0, 1]),
 AZ('chain', '葉藍ができるまで', steps=[{'label': '細かく\n刻む', 'col': GREEN}, {'label': '葉と茎を\nより分ける', 'col': GREEN, 'sub': '青のもとは葉だけ'}, {'label': '天日で\n乾かす', 'col': OLIVE}, {'label': '葉藍', 'col': '#5E5A30'}], hi=1),
 AZ('chain', '葉藍ができるまで', steps=[{'label': '細かく\n刻む', 'col': GREEN}, {'label': '葉と茎を\nより分ける', 'col': GREEN}, {'label': '天日で\n乾かす', 'col': OLIVE, 'sub': 'からからに'}, {'label': '葉藍', 'col': '#5E5A30'}], hi=2),
 AZ('chain', '葉藍ができるまで', steps=[{'label': '細かく\n刻む', 'col': GREEN}, {'label': '葉と茎を\nより分ける', 'col': GREEN}, {'label': '天日で\n乾かす', 'col': OLIVE}, {'label': '葉藍', 'col': '#5E5A30', 'sub': '乾いた葉'}], hi=3),
 P('farmers', [1200, 667, 0], (1400, 1300), to=[1600, 667, 0], stamp='農家の一年の屏風 · 江戸時代', text=T('ここからが', '藍師の本当の仕事')),
 CARD('9月の大安の日', '寝せ込み', kicker='秋の初め', gold=1),
 pile(water=1, labels=[LB('寝床', 300, 800, '専用の床'), LB('葉藍に水をかけて混ぜる', 1300, 380)]),
 pile(labels=[LB('寝床', 300, 800, '専用の床'), LB('高さ 1mほど', 1300, 380, '積み上げて寝かせる', hi=1)]),
 pile(stage=1, heat=1, labels=[LB('じわじわと', 1300, 380, '熱を帯びる')]),
 pile(stage=1, heat=1, labels=[LB('目に見えない', 1300, 380, '小さな生き物が葉を分解')]),
 pile(stage=1, heat=1, temp=60, labels=[LB('鼻をつく', 340, 330, '強いにおい')]),
 pile(stage=1, water=1, turns=1, labels=[LB('約5日ごと', 1300, 380, '崩して水を打ち、積み直す')]),
 pile(stage=1, turns=3, labels=[LB('切り返し', 1300, 380, hi=1)]),
 pile(stage=1, turns=20, labels=[LB('20回ほど', 1300, 380, '繰り返す', hi=1)]),
 pile(stage=1, turns=4, mark4=1, top=1, labels=[LB('4回目の切り返し', 1300, 380, '2番刈りの葉も加える', hi=1)]),
 pile(stage=1, turns=20, day='9月 → 冬の入り口'),
 pile(stage=2, turns=20, day='およそ100日', labels=[LB('黒い土のような塊', 1300, 380)]),
 pile(stage=2, turns=20, day='およそ100日', labels=[LB('すくも', 1300, 380, hi=1)]),
 CARD('いちばん難しいのは、', '水の加減。'),
 ROWS('水の加減', [('多すぎれば', '葉が腐る'), ('少なすぎれば', '発酵が止まる')]),
 ROWS('水の加減', [('多すぎれば', '葉が腐る'), ('少なすぎれば', '発酵が止まる'), ('藍師は', '温度計でなく手の感触とにおい', True)]),
 CARD('水加減だけを受け持つ', '水師という職人も。'),
 CARD('すくもができても、', 'まだ布は染まらない。'),
 vat(adds=adds(2, 1), labels=[LB('紺屋', 380, 330, '染め屋')]),
 vat(adds=adds(4, 3)),
 vat(adds=adds(4), bact=1, labels=[LB('再び発酵', 380, 330, '毎日かき混ぜ、色とにおいを確かめる')]),
 vat(adds=adds(4), liquid='ready', foam=1, labels=[LB('藍の華', 380, 330, '液の表面に浮かぶ泡', hi=1)]),
 vat(adds=adds(4), liquid='ready', foam=1, labels=[LB('藍建て', 380, 330, hi=1)]),
 vat(adds=adds(4), liquid='weak', labels=[LB('加減を誤ると', 380, 330, '藍は力を失い、布を染めない')]),
 vat(liquid='ready', foam=1, dip=DIP(), labels=[LB('白い布をひたし', 380, 330, 'ゆっくり引き上げる')]),
 vat(liquid='ready', foam=1, dip=DIP(), labels=[LB('青ではなく', 380, 330)]),
 vat(liquid='ready', foam=1, dip=DIP(.6), labels=[LB('見る見る', 380, 330, '青へと変わる', hi=1)]),
 AZ('shades', 'ひたしては空気にさらす（色は目安）', items=[{'label': '1度目', 'col': '#93B2D0', 'sub': '淡い色'}, {'label': '何度か', 'col': '#5F86B2'}, {'label': 'さらに', 'col': '#36598A'}, {'label': '深い紺', 'col': '#1D2D4C'}]),
 AZ('shades', 'ひたしては空気にさらす（色は目安）', items=[{'label': '1度目', 'col': '#93B2D0', 'sub': '淡い色'}, {'label': '何度か', 'col': '#5F86B2'}, {'label': 'さらに', 'col': '#36598A'}, {'label': '深い紺', 'col': '#1D2D4C', 'hi': True}], note='重ねるほど、深い紺へ'),
 AZ('chain', 'あの青ができるまで', steps=[{'label': '葉を育てて\n刻む', 'col': GREEN}, {'label': '乾かす', 'col': OLIVE}, {'label': '100日\n発酵', 'col': SUKUMO}], dt=.3),
 AZ('chain', 'あの青ができるまで', steps=[{'label': '灰汁と石灰で\n甕を建てる', 'col': '#2A3550'}, {'label': '布を\nひたす', 'col': YG}, {'label': '空気に\nさらす', 'col': BLUE}], dt=.3),
 CARD('どれか1つでも欠ければ、', 'あの青は生まれない。'),
 CARD('1人が一代のうちに', '思いつけたとは考えにくい。', fs=66),
 # 04 甕の中の働き手 (118-135)
 CH('04', '甕の中の働き手', '現代の研究', BG_KONYA),
 vat(kicker='甕の中（模式図）', liquid='ready', bact=1, labels=[LB('現代の研究', 380, 330, '一端が少しずつ明らかに')]),
 TL('日本の藍の発酵液', [1995, 2025], 5, [{'y': 2004, 'label': '知られていなかった細菌', 'sub': '2004年以降 相次いで報告', 'side': 1, 'hi': True}]),
 vat(kicker='甕の中（模式図）', liquid='ready', bact=1, labels=[LB('強いアルカリ性', 380, 330, '灰汁と石灰のため')]),
 vat(kicker='甕の中（模式図）', liquid='ready', bact=1, labels=[LB('強いアルカリ性', 380, 330, '灰汁と石灰のため'), LB('空気が少ない', 1250, 330)]),
 vat(kicker='甕の中（模式図）', liquid='ready', bact=1, labels=[LB('乳酸菌の仲間の細菌', 380, 330, 'ふつうの生き物には暮らしにくい所で', hi=1)]),
 AZ('chain', '細菌の働き（考えられていること）', steps=[{'label': '水に溶けない\n青い色素', 'col': BLUE}, {'label': '水に溶ける\n形', 'col': YG}], arrows=['細菌が変える'], hi=1),
 ROWS('仕込みの初め', [('液を熱く', '強いアルカリ性に保つ'), ('すると', '藍建てに役立つ細菌だけが残るらしい', True)]),
 CARD('灰汁の加減や温度の管理は、', '細菌の世界を整える作業。', fs=64),
 AZ('chain', '空気にさらすと青くなる理由', steps=[{'label': '水に溶ける\n形', 'col': YG}, {'label': '空気の中の\n酸素', 'col': '#E8E0D2'}, {'label': 'もとの\n青い色素', 'col': BLUE}], arrows=['結びつく', '']),
 AZ('chain', '空気にさらすと青くなる理由', steps=[{'label': '水に溶ける\n形', 'col': YG}, {'label': '空気の中の\n酸素', 'col': '#E8E0D2'}, {'label': 'もとの\n青い色素', 'col': BLUE}], arrows=['結びつく', ''], hi=2),
 AZ('chain', '糸の奥で', steps=[{'label': '糸の奥へ\nしみこむ', 'col': YG}, {'label': '溶けない\n青に戻る', 'col': BLUE}, {'label': '洗っても\n落ちにくい', 'col': BLUE}], hi=1),
 AZ('chain', '糸の奥で', steps=[{'label': '糸の奥へ\nしみこむ', 'col': YG}, {'label': '溶けない\n青に戻る', 'col': BLUE}, {'label': '洗っても\n落ちにくい', 'col': BLUE}], hi=2),
 CARD('細菌の名前がわかっても、', 'なぜたどり着けたかは別の話。', fs=64),
 KONYA(400, 900, text=T('昔の紺屋', '細菌など知らなかった')),
 KONYA(900, 1500, text=T('それでも', '甕の機嫌を見分けた')),
 CARD('その知恵は、', 'どこから来たのか。'),
 th4(),
 # 05 酒と味噌の知恵 (136-156)
 CH('05', '酒と味噌の知恵', '説 1', B('ricefield', None, 2300, .3)),
 CARD('目に見えない働き手に、', '仕事を任せる技。'),
 ferm(1),
 ferm(2),
 ROWS('発酵の仕事', [('見張る', '温度と水気'), ('確かめる', 'においと手触り')]),
 ferm(3, hi=[2]),
 ferm(4, hi=[2, 3]),
 P('farmers', [1200, 667, 0], (1500, 1400), to=[800, 667, 0], stamp='農家の一年の屏風 · 江戸時代', text=T('農家にとって', '毎年の当たり前の仕事')),
 pile(kicker='すくもの山（模式図）', stage=1, heat=1, labels=[LB('藍師や紺屋の仕事も', 1300, 380, 'それとよく似ている')]),
 CARD('アトキンソン', kicker='もう一度、この人'),
 ROWS('アトキンソンが目を向けたもの', [('藍', 'ジャパンブルー'), ('日本の酒', '醸造の研究でも知られる', True)]),
 ROWS('アトキンソンが目を向けたもの', [('藍', 'ジャパンブルー'), ('日本の酒', '醸造の研究でも知られる'), ('両方に', '偶然ではないのかもしれない', True)]),
 CARD('外から来た目には、', '同じ発酵の国の技。'),
 P('st_street2', stamp='大阪 · ' + ST_ALBUM, text=T('情景を', '思い浮かべてみたい')),
 P('st_street2', text=T('冬の朝', '酒蔵から帰った男が藍の甕をのぞく'), stamp='大阪 · ' + ST_ALBUM),
 vat(kicker='情景（模式図）', liquid='ready', foam=1, labels=[LB('今日は少し', 380, 330, 'ぬるいな')]),
 vat(kicker='情景（模式図）', liquid='ready', foam=1, labels=[LB('今日は少し', 380, 330, 'ぬるいな'), LB('酒の仕込みを', 1250, 330, '見張る手つきと同じ', hi=1)]),
 WEAK(1, '酒と味噌の知恵'),
 THEO('発酵で藍を建てる技', [{'k': '日本', 'name': 'あった'}, {'k': 'インド', 'name': 'あった'}, {'k': 'ヨーロッパ', 'name': 'あった'}]),
 P('india_resist', [728, 969, 0], (1400, 1400), stamp='インドの藍染め · 18世紀', text=T('インドやヨーロッパにも', '古くから')),
 ROWS('説 1 · 酒と味噌の知恵', [('強み', '発酵の文化が藍の技を育てた'), ('弱点', '日本だけが青の国の理由にならない', True)]),
 # 06 暴れ川の贈り物 (157-177)
 CH('06', '暴れ川の贈り物', '説 2', BG_YOSHINO),
 MAP(JAPAN, places=[PL(YOSHINO, '吉野川', -1, col='gold', sub='四国三郎'), PL(TONE, '利根川', 1), PL(CHIKUGO, '筑後川', -1)], note='日本三大暴れ川'),
 P('yoshino_z12', YOSHINO, (50000, 38000), text=T('昔の吉野川', '毎年のようにあふれた')),
 P('yoshino_z12', [34.07, 134.5], (34000, 28000), text=T('台風の季節', '田畑は水につかる')),
 ROWS('台風と作物', [('米', '秋の実りの前に流されるおそれ')], bg=B('ricefield', None, 2300, .3)),
 ROWS('台風と作物', [('米', '秋の実りの前に流されるおそれ'), ('藍', '台風の前、夏に刈り取れる', True)], bg=B('ricefield', None, 2300, .3)),
 P('kamiita_z15', KCAM, (6500, 5600), text=T('川があふれるたびに', '肥えた土が畑に')),
 CARD('藍は、', '多くの肥料を必要とする作物。', fs=66),
 P('aizumi_z14', [34.10, 134.47], (13000, 11000), text=T('洪水が運ぶ新しい土', '畑を毎年よみがえらせた')),
 CARD('藩も、堤防を築くより', '藍作りを優先したと伝わる。', fs=64),
 to_japan('藍商人は各地に店を構えた'),
 P('aizumi_z14', AIZUMI, (9000, 8000), rings=[{'at': AIZUMI, 'r': 60, 'label': '藍住町', 'side': 1, 'col': 'gold', 'sub': '藍の名を持つ町'}]),
 P('st_farm', stamp=ST_ALBUM, text=T('情景を', '思い浮かべてみたい')),
 P('st_farm', stamp=ST_ALBUM, text=T('秋の大水のあと', '農家の親子が畑に出る')),
 P('ricefield', stamp='田畑の写真 · 1870〜80年代', text=T('泥をかぶった畑', '子は肩を落とす')),
 AZ('plant', '来年の藍（模式図）', labels=[LB('来年の藍は', 1360, 420, 'よく育つぞ', hi=1)]),
 AZ('plant', '来年の藍（模式図）', labels=[LB('泥の黒さと手ざわりで', 1360, 420, '土の良し悪しを見分ける')]),
 WEAK(2, '暴れ川の贈り物'),
 CARD('川の土は畑を作ったが、', '青の技までは生まない。', fs=66),
 MAP(JAPAN, regions=[{'at': [36.3, 139.3], 'rx': 1.6, 'ry': 1.2, 'col': 'cream'}, {'at': [35.0, 136.6], 'rx': 1.4, 'ry': 1.0, 'col': 'cream'}, {'at': [34.0, 134.2], 'rx': 1.1, 'ry': .6, 'col': 'gold'}, {'at': [33.6, 130.7], 'rx': 1.2, 'ry': .9, 'col': 'cream'}, {'at': [38.4, 140.6], 'rx': 1.3, 'ry': 1.4, 'col': 'cream'}], note='藍が育つ土地は日本の各地にあった（図は目安）'),
 ROWS('説 2 · 暴れ川の贈り物', [('強み', '洪水の土が藍の畑を育てた'), ('弱点', 'なぜ阿波だけか、川だけでは説明できない', True)]),
 # 07 木綿と紺屋 (178-198)
 CH('07', '木綿と紺屋', '説 3', BG_KONYA),
 ROWS('庶民の着る物', [('それまで', '麻などで織った布')]),
 ROWS('庶民の着る物', [('それまで', '麻などで織った布'), ('戦国時代〜江戸時代', '木綿が国内で作られる', True)]),
 CARD('柔らかく、暖かく、', '肌触りもよい。', kicker='木綿'),
 P('kimono_sum', stamp='夏の着物 · 19世紀', text=T('江戸時代の後半', '木綿が着る物の中心に')),
 P('sashiko', [900, 1000, 0], (1760, 1700), stamp='刺し子の上着 · 19世紀', text=T('藍は', '木綿をよく染めた')),
 to_japan('紺屋は各地に · 甕を満たすすくもの多くを阿波から'),
 CARD('木綿の生産が増えると、', '阿波藍を求める声が高まった。', fs=64),
 THEO('藍で染めた暮らしの布', [{'k': '着る', 'name': '着物'}, {'k': '使う', 'name': '手ぬぐい'}, {'k': '店先', 'name': 'のれん'}, {'k': '寝る', 'name': '布団の表'}]),
 P('st_shop', stamp='神戸 · ' + ST_ALBUM, text=T('明治の外国人が見た青い町', 'この流れの行き着いた姿')),
 KONYA(300, 800, text=T('情景を', '思い浮かべてみたい')),
 KONYA(300, 1200, text=T('町の紺屋の店先', '染め上がった反物')),
 KONYA(1200, 2000),
 P('kimono_child', [900, 1100, 0], (1760, 1700), stamp='子どもの着物 · 19世紀末ごろ', text=T('その子の着物も', '同じ甕で染めた紺色')),
 CARD('紺屋の白袴', kicker='ことわざ', sub='人の布を染めるのに忙しく、自分の袴を染める暇もない'),
 P('stencil', stamp='染め物の型紙 · 19世紀', text=T('町には紺屋があふれ', '青を求める客が絶えない')),
 WEAK(3, '木綿と紺屋'),
 P('india_resist', [728, 969, 0], (1400, 1400), stamp='インドの木綿 · 18世紀', text=T('木綿は', '世界の各地で着られていた')),
 CARD('木綿が広まっても、', '青の国になるとは限らない。', fs=66),
 AZ('shades', '木綿の色（色は目安）', items=[{'label': '茶', 'col': '#7A5636'}, {'label': '鼠色', 'col': '#7E7E78'}, {'label': '紺', 'col': '#22385E'}], note='日本でも、木綿はさまざまな色に染められていた'),
 ROWS('説 3 · 木綿と紺屋', [('強み', '木綿の広がりが青を庶民の色に'), ('弱点', '木綿は世界中にあり、色もさまざま', True)]),
 # 08 説4 暮らしに役立つ青 (199-211)
 CH('08', '暮らしに役立つ青', '説 4', B('sashiko', None, 1700, .3)),
 CARD('藍で染めた布には、', '暮らしに役立つ働き？', kicker='説 4'),
 P('sashiko', [900, 1300, 0], (1500, 1400), stamp='刺し子の上着 · 19世紀', text=T('何度も染めた木綿', '丈夫で汚れが目立たない')),
 CARD('藍の野良着は、', 'マムシや虫を寄せつけない？', kicker='言い伝え', fs=66),
 P('ricefield', stamp='田畑の写真 · 1870〜80年代', text=T('畑で働き、山に入る人々', '何よりありがたい性質')),
 P('st_village', stamp='鎌倉 · ' + ST_ALBUM, text=T('情景を', '思い浮かべてみたい')),
 P('st_village', stamp='鎌倉 · ' + ST_ALBUM, text=T('夏の山道', '藍の野良着を着た祖父')),
 CARD('この色を着ていれば、', '虫は寄ってこない。', kicker='祖父の言葉'),
 P('kimono_child', [900, 900, 0], (1700, 1600), stamp='子どもの着物 · 19世紀末ごろ', text=T('孫は', '少し誇らしげに胸を張る')),
 WEAK(4, '暮らしに役立つ青'),
 CARD('虫よけの働きは、', '確かめられたとは言いにくい。', fs=64),
 ROWS('説 4 · 暮らしに役立つ青', [('強み', '丈夫で汚れが目立たない'), ('弱点', '藍以外の染め物でも得られる', True)]),
 ROWS('説 4 · 暮らしに役立つ青', [('強み', '丈夫で汚れが目立たない'), ('弱点', '藍以外の染め物でも得られる'), ('もう1つ', '言い伝えが先で、理由はあとから？', True)]),
 # 09 決着はついていない (212-228)
 CH('09', '決着はついていない', '4つの説', BG_KONYA),
 th4(hi=[0]),
 th4(hi=[1]),
 th4(hi=[2, 3]),
 CARD('どの説も、', '最後の一手を打てずにいる。', fs=66),
 CARD('4つの説は、', '互いを打ち消し合わない。'),
 AZ('chain', '1本の流れとして見ると', steps=[{'label': '発酵の知恵', 'col': SUKUMO}, {'label': '洪水の土で\n藍を育てる', 'col': GREEN}, {'label': '広まった木綿を\n藍で染める', 'col': BLUE}, {'label': '丈夫な\n野良着に', 'col': '#22385E'}], hi=[0, 1]),
 AZ('chain', '1本の流れとして見ると', steps=[{'label': '発酵の知恵', 'col': SUKUMO}, {'label': '洪水の土で\n藍を育てる', 'col': GREEN}, {'label': '広まった木綿を\n藍で染める', 'col': BLUE}, {'label': '丈夫な\n野良着に', 'col': '#22385E'}], hi=[2, 3]),
 AZ('chain', '1本の流れとして見ると', steps=[{'label': '発酵の知恵', 'col': SUKUMO}, {'label': '洪水の土で\n藍を育てる', 'col': GREEN}, {'label': '広まった木綿を\n藍で染める', 'col': BLUE}, {'label': '丈夫な\n野良着に', 'col': '#22385E'}], note='いくつもの説が、1本の流れの中で重なり合う'),
 pile(kicker='最初の1歩', labels=[LB('誰が、いつ初めて', 1300, 380, '葉を寝かせて発酵させたのか', hi=1)]),
 CARD('最初の1歩を記した記録は、', '見つかっていない。', fs=66),
 AZ('shades', '下池山古墳の縞（模式図 · 色は目安）', items=STRIPE, note='どこで、どんな方法で染められたのかは、まだわかっていない'),
 P('textile19', stamp='藍の布 · 19世紀', text=T('答えは', '布の切れ端や古い帳面の中に？')),
 P('katazome', stamp=KASURI, text=T('古い文書を', '1枚ずつ読み解く')),
 era(),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全て。'),
 # 10 今も続く藍の床 (229-278)
 CH('10', '今も続く藍の床', '阿波藍のその後', BG_KAMIITA),
 BARS('徳島の藍の作付け', [{'label': '1903年（明治36年）', 'value': 15000, 'text': '1万5000町歩あまり', 'hi': True}], max=22000, note='全国の3ぶんの1ほど · 1町歩はおよそ1ヘクタール'),
 THEO('押し寄せた別の藍', [{'k': 'ドイツ', 'name': '化学的に\n作られた藍'}, {'k': 'インド', 'name': '安い藍が\n大量に'}]),
 CARD('手間のかかる阿波藍は、', '値で太刀打ちできなかった。', fs=66),
 BARS('徳島の藍の作付け', [{'label': '1903年（明治36年）', 'value': 15000, 'text': '1万5000町歩あまり'}, {'label': '1912年（明治45年）', 'value': 3000, 'text': '3000ヘクタールを割る', 'hi': True}], max=22000, note='わずか9年後'),
 BARS('徳島の藍の作付け', [{'label': '1903年（明治36年）', 'value': 15000, 'text': '1万5000町歩あまり'}, {'label': '1912年（明治45年）', 'value': 3000, 'text': '3000ヘクタールを割る'}, {'label': '昭和の初め', 'value': 500, 'text': '500ヘクタールほど', 'hi': True}], max=22000),
 CARD('日本中を染めた青は、', '一度は途絶えかけた。'),
 P('kamiita_z15', KCAM, (6500, 5600), text=T('それでも', 'すくもを作る火は消えなかった')),
 P('kamiita_z15', [34.1145, 134.405], (4200, 3800), rings=[{'at': KAMIITA, 'r': 60, 'label': '上板町', 'side': 1, 'col': 'gold', 'sub': '今も9月の大安の日に寝せ込み'}]),
 pile(kicker='今も続く寝せ込み（模式図）', stage=1, water=1, turns=5, labels=[LB('約5日ごと', 1300, 380, '水を打っては切り返す')]),
 to_japan('12月 · すくもは各地の紺屋へ'),
 vat(kicker='今の紺屋（模式図）', adds=adds(4), liquid='ready', labels=[LB('薬品を使わない', 380, 330)]),
 CARD('天然灰汁発酵建て', kicker='その染め方', fs=84, gold=0),
 vat(kicker='今の紺屋（模式図）', liquid='ready', foam=1, labels=[LB('毎朝かき混ぜ', 380, 330, '色とにおいで機嫌を見る')]),
 vat(kicker='今の紺屋（模式図）', liquid='ready', foam=1, labels=[LB('うまく建った甕は', 380, 330, '何か月も布を染め続ける', hi=1)]),
 vat(kicker='今の紺屋（模式図）', liquid='weak', labels=[LB('気温が急に下がる', 380, 330, '灰汁の加減を誤る'), LB('甕は弱ってしまう', 1250, 330)]),
 vat(kicker='今の紺屋（模式図）', liquid='ready', bact=1, labels=[LB('暑い日も寒い日も', 380, 330, '甕の中の細菌を守り続ける', hi=1)]),
 AZ('chain', '変わらない骨格', steps=[{'label': '葉を育てて\n乾かす', 'col': GREEN}, {'label': '100日かけて\nすくもに', 'col': SUKUMO}], dt=.3),
 AZ('chain', '変わらない骨格', steps=[{'label': '葉を育てて\n乾かす', 'col': GREEN}, {'label': '100日かけて\nすくもに', 'col': SUKUMO}, {'label': '灰汁で\n建てる', 'col': '#2A3550'}, {'label': '布を\n染める', 'col': BLUE}], hi=[2, 3], dt=.3),
 KONYA(600, 1400, text=T('道具や暮らしは変わっても', '骨格は江戸の頃のまま')),
 CARD('藍が求める手間と辛抱は、', 'ごまかしがきかない。', fs=66),
 P('textile19', stamp='藍の布 · 19世紀', text=T('あなたの家の箪笥にも', '紺色の手ぬぐいや作務衣')),
 P('noren_wave', stamp='のれん · 19世紀', text=T('祭りの法被', '店先ののれん')),
 AZ('shades', '使うほどに手になじむ（色は目安）', items=[{'label': '新しい紺', 'col': '#1F3354'}, {'label': '洗うたびに', 'col': '#33507C'}, {'label': '落ち着いた色', 'col': '#56739A', 'hi': True}]),
 THEO('あの色の向こうに', [{'k': '藍師', 'name': '100日かけて\n葉を寝かせる'}, {'k': '紺屋', 'name': '甕を守る'}]),
 P('shimoike_z16', TENRI, (2600, 2200), text=T('さらにその奥に', '1700年以上前の誰かの手')),
 AZ('chain', '名も残らない人々', steps=[{'label': '緑の葉', 'col': GREEN}, {'label': '灰', 'col': GREY}, {'label': '水', 'col': WATER}, {'label': '青', 'col': BLUE}], hi=3),
 era([{'y': 2026, 'label': '今', 'sub': '私たちの暮らし', 'side': 1, 'hi': True}]),
 CARD('見慣れた紺の手ぬぐい1枚さえ、', '少し違って見えてこないだろうか。', fs=60),
 P('st_yoko1', text=T('明治の初め', 'ジャパンブルー'), stamp=ST_ALBUM),
 CARD('国の名で呼ぶほかに、', '言い表しようのない色。'),
 CARD('声高に言う必要は、', 'ないのかもしれない。'),
 KONYA(1000, 1800, text=T('緑の葉を青に変える手間', '長く手放さずに来た')),
 P('st_street2', stamp='大阪 · ' + ST_ALBUM, text=T('そこに', 'この国の暮らしの厚み')),
 P('weaving', [792, 1300, 0], (1500, 1500), to=[792, 1100, 0], stamp='喜多川歌麿 · 1800年ごろ'),
 CARD('それだけで、', '十分なのだと思う。'),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0]),
 th4('あなたはどの説？', hi=[1]),
 th4('あなたはどの説？', hi=[2]),
 th4('あなたはどの説？', hi=[3]),
 COMMENT('あなたの考えを', 'コメント欄で聞かせてください'),
 COMMENT('藍染めの思い出も', 'ふるさとの紺屋の話もぜひ'),
 P('sashiko', [900, 1100, 0], (1700, 1600), stamp='刺し子の上着 · 19世紀', text=T('次に紺色の布を', '手に取るときに')),
 AZ('chain', 'その青は', steps=[{'label': '緑の葉', 'col': GREEN}, {'label': '青', 'col': BLUE}], hi=1),
 P('kimono_sum', stamp='夏の着物 · 19世紀', text=T('博物館のガラスの向こうの', '昔話ではない')),
 P('st_men', stamp='手彩色の写真 · 1870年代', text=T('あなたの暮らしの中で', '今も息づく歴史')),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 P('yoshino_z12', YOSHINO, (56000, 46000), text=T('これからも', '伝統の奥にある謎を1つずつ')),
 CARD('それではまた、', '次の謎で。', bg=BG_YOSHINO),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {20: '01', 50: '02', 76: '03', 118: '04', 136: '05', 157: '06', 178: '07', 199: '08', 212: '09', 229: '10'}
for n, num in CHK.items(): assert S[n - 1].get('num') == num, (n, num, S[n - 1])
ASR = {}

def credit(imgs):
    g = [i for i in imgs if i in GSI_KEYS]; ph = [PHOTO[i] for i in imgs if i in PHOTO]
    return '・'.join((['出典：国土地理院（空中写真）'] if g else []) + ph)
def fit(k, sp):
    if k not in A or A[k]['z'] is not None: return sp
    return min(sp, int(A[k]['w'] * .98), int(A[k]['h'] * 16 / 9 * .98))
def resolve(s):
    if s.get('layout') == 'photo' and s.get('at') is None: s['at'] = ctr(s['img'])
    s.pop('fb', None)
    if s.get('bg') and s['bg'].get('at') is None: s['bg'] = dict(s['bg'], at=ctr(s['bg']['img']))
    for l in s.get('labels') or []: l.pop('from_', None)
    return s
for i, (s, l) in enumerate(zip(S, lines)):
    s = S[i] = resolve(dict(s))
    for k in [k for k, v in s.items() if v is None]: s.pop(k)
    if s.get('layout') == 'photo':
        assert s['img'] in A, s['img']
        s['span'] = [fit(s['img'], v) for v in s['span']]
    if s.get('bg'): s['bg'] = dict(s['bg'], span=fit(s['bg']['img'], s['bg']['span']))
    imgs = [i for i in [s.get('img')] + ([s['bg']['img']] if s.get('bg') else []) if i]
    if imgs:
        c = credit(imgs); keep = s.get('source', '')
        s['source'] = (keep + '・' + c) if keep and not keep.startswith('出典：国土地理院') else c
    t = say(l['id'], l['text'])
    if t != l['text']: s['say'] = t
ALWAYS = {'timeline', 'bars', 'aizome'}
def same_picture(a, b):
    if a['layout'] != b['layout']: return False
    if a['layout'] == 'photo': return a['img'] == b['img']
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
used = sorted({PHOTO[s['img']] for s in S if s.get('img') in PHOTO} | {PHOTO[s['bg']['img']] for s in S if s.get('bg') and s['bg']['img'] in PHOTO})
artists = sorted({re.sub(r'^(画像|写真)：(.*?)・.*', r'\2', c) for c in used if '：' in c and '・' in c and not c.startswith('画像：メトロ')})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '阿波藍 ジャパンブルーの謎', 'title_en': 'Awa Indigo: The Mystery of Japan Blue', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・染織品・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。古墳時代の鏡・インドや欧州の布は参考の資料です',
                   '音声　VOICEVOX:青山龍星',
                   '蓼藍・すくもの山・藍甕・色見本は、台本をもとにした模式図です。色は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
