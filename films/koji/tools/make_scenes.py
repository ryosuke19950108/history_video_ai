#!/usr/bin/env python3
"""Scene assignment for 毒を作らない麹菌の謎 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; 米を蒸す。…種を残す。 and 温度計もない。… are joined by tools/merge_lines.py), in order → scenes.json.
Layouts: index.html `L.*` (koji is this film's addition: steamed rice grains with koji mold, a chain cut into sugar or amino acids, a magnified Aspergillus head
beside its toxic relative, gene strips, the koji room with its heat, ash as a checkpoint, a family tree of strains, ancestors crossing, shelves of seed koji —
all schematics without figures; aizome (chain) is reused from the 阿波藍 film).
Pictures: GSI aerials, and CC0 works from The Metropolitan Museum of Art and the Art Institute of Chicago (sake prints by Hokusai, Gakutei, Utamaro, Choki and Harunobu,
Utamaro's kitchen, Shun'ei's rice planting, Whistler's turkeys, microscopes, the Kitano shrine screen and scroll, Stillfried & Co.'s 1870s photographs).
No public-domain photograph of koji making was found, so koji is drawn. The script's section headings are chapter cards (CH)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

GSI_KEYS = ('harimaair', 'kyotoair')
JA = {'Katsushika Hokusai': '葛飾北斎', 'Kitagawa Utamaro': '喜多川歌麿', 'Yashima Gakutei': '八島岳亭', 'Eishosai Choki': '栄松斎長喜', "Katsukawa Shun'ei": '勝川春英',
      'James McNeill Whistler': 'ホイッスラー', 'Niwa Tokei': '丹羽桃渓', 'Gyodai': '暁台', 'Utagawa Hiroshige II (Shigenobu)': '二代歌川広重', 'Suzuki Harunobu': '鈴木春信',
      'Claude-Siméon Passemant': 'パスマン', 'Studio of Kano Takanobu': '狩野孝信の工房', 'Raimund von Stillfried': 'シュティルフリート'}
PHOTO = {}
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if not r['source'].startswith('GSI'):
        c = r['credit']
        for en, ja in JA.items(): c = c.replace(en, ja)
        c = re.sub(r'(Unknown|Unidentified)[^・]*・', '', c)
        PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = c.replace('Public domain', 'パブリックドメイン')

A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), **kw}
def FULL(k): return min(A[k]['w'] * .98, A[k]['h'] * 16 / 9 * .98) if k in A and A[k]['z'] is None else 1500
def CB(key, a=.34): return {'clip': key, 'a': a}   # a film clip faintly behind a card
def CLIP(key, start=0, **kw): return {'layout': 'clip', 'clip': key, 'start': start, **kw}   # a public-domain / CC0 film clip (assets/clips/<key>/)
def PF(img, z0=1.0, z1=.86, **kw): f = FULL(img); return P(img, None, (int(f * z0), int(f * z1)), **kw)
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

LX = 1360   # label column right of the drawings
def KJ(mode, kicker=None, **kw): return {'layout': 'koji', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def rice(labels=(), k='蒸した米と麹菌（拡大の模式図）', **kw): return KJ('rice', k, labels=list(labels), **kw)
def brk(labels=(), k='麹菌の働き（模式図）', **kw): return KJ('break', k, labels=list(labels), **kw)
def mold(labels=(), k='麹菌の姿（拡大の模式図）', **kw): return KJ('mold', k, labels=list(labels), **kw)
def genes(labels=(), k='遺伝情報（模式図）', **kw): return KJ('genes', k, labels=list(labels), **kw)
def room(labels=(), k='麹室の仕事（模式図）', **kw): return KJ('room', k, labels=list(labels), **kw)
def gate(labels=(), k='灰の関所（説3の模式図）', **kw): return KJ('gate', k, labels=list(labels), **kw)
def tree(labels=(), k='麹菌の家系（模式図）', **kw): return KJ('tree', k, labels=list(labels), **kw)
def mix(labels=(), k='麹菌の祖先（模式図）', **kw): return KJ('mix', k, labels=list(labels), **kw)
def shelf(labels=(), k='種麹屋（模式図）', **kw): return KJ('shelf', k, labels=list(labels), **kw)
FOODS = [{'label': '味噌', 'col': '#B07A3E'}, {'label': '醤油', 'col': '#5A3A22'}, {'label': 'みりん', 'col': '#D9B46A'}, {'label': '日本酒', 'col': '#E6EAEE'}]
def foods(hi=None, **kw): return AZ('chain', '麹菌から生まれるもの', steps=FOODS, hi=hi, dt=.25, **kw)
STEPS = [{'label': '米を\n蒸す', 'col': '#EFE9DA'}, {'label': '種を\n振る', 'col': '#B7C46A'}, {'label': '熱を\n見張る', 'col': '#E07A6A'}, {'label': '種を\n残す', 'col': '#8FE0E2'}]
def steps(hi=None, **kw): return AZ('chain', '麹作りの手順', steps=STEPS, hi=hi, dt=.25, **kw)
SAKE3 = [{'label': '一\n麹', 'col': '#EFE9DA'}, {'label': '二\n酛', 'col': '#D6C79A'}, {'label': '三\n造り', 'col': '#8FE0E2'}]
def sake3(hi=None, **kw): return AZ('chain', '一麹二酛三造り', steps=SAKE3, hi=hi, dt=.3, **kw)
OVL = [{'label': '幸運な\n出会い', 'col': '#6E9AB0'}, {'label': '次へ\nつなぐ', 'col': '#C9A46A'}, {'label': '灰が\n遠ざける', 'col': '#B8B4AA'}, {'label': '種を\n守る店', 'col': '#8FE0E2'}]
def ovl(hi=None, **kw): return AZ('chain', '重なりとして見ると', steps=OVL, hi=hi, dt=.3, **kw)
TH4 = [{'k': '説 1', 'name': '人が\n選んだ'}, {'k': '説 2', 'name': '元から\n無毒'}, {'k': '説 3', 'name': '灰の\n関所'}, {'k': '説 4', 'name': '種を\n守る店'}]
def th4(kicker='4つの見方', hi=None, **kw): return THEO(kicker, TH4, hi=hi, **kw)
KOJI2 = [('餅麹', '粉を練って固め、カビを生やす · 大陸で主流'), ('散麹（ばらこうじ）', '蒸した米の1粒1粒に生やす · 今はほぼ日本だけ')]
def koji2(i, **kw): return ROWS('麹の2つの形', [(a, b, 1) if j == i else (a, b) for j, (a, b) in enumerate(KOJI2)], **kw)
SEED = [('温度', '30度'), ('湿度', '98%'), ('時間', '120時間'), ('芽を出す胞子', '95%以上')]
def seed(i, **kw): return ROWS('京都の種麹屋の例', [(a, b, 1) if j == i else (a, b) for j, (a, b) in enumerate(SEED)], **kw)
SHOP = [('1953年ごろの名簿', '30軒あまり'), ('今', '全国で10軒ほど'), ('京都', '1軒だけとされる')]
def shop(i, **kw): return ROWS('種麹屋の数', [(a, b, 1) if j == i else (a, b) for j, (a, b) in enumerate(SHOP)], **kw)
def ev(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
def hi_(e): return dict(e, hi=True)
E713 = ev(713, '風土記をまとめる命', '播磨国風土記', 1); E927 = ev(927, '延喜式', 'よねのもやし', -1); E1444 = ev(1444, '麹座が力を失う', '京都の騒ぎ', 1)
E1960 = ev(1960, '七面鳥の騒ぎ', 'アフラトキシン', -1); E2005 = ev(2005, '麹菌の遺伝情報を解読', '約1万2000個の遺伝子', 1); E2006 = ev(2006, '国菌に選ばれる', '日本醸造学会', -1)
E2019 = ev(2019, '82株の比較', '東京工業大学など', 1); E2024 = ev(2024, '無形文化遺産', '伝統的酒造り', -1)
def otl(evs, **kw): return TL('麹の記録', [600, 1600], 200, list(evs), **kw)
def mtl(evs, **kw): return TL('麹菌の研究', [1950, 2030], 10, list(evs), **kw)
JAPAN = {'c': [35.6, 135.0], 'w': 17}; KINKI = {'c': [34.95, 135.3], 'w': 3.4}; EA = {'c': [34.0, 121.0], 'w': 34}
KYOTO = [35.011, 135.768]; HARIMA = [34.83, 134.69]; KITANO = [35.031, 135.735]; CHINA = [34.3, 112.0]; NARA = [34.68, 135.8]
HM = 26000; KM = 26000
BG_KY = B('kyotoair', None, 24000, .38); BG_HA = B('harimaair', None, 24000, .38)
ST_HOK = '北斎 · 酒樽と蜜柑（摺物）· 1820年'; ST_NY = '八島岳亭 · 新年の酒（摺物）· 1810〜20年ごろ'; ST_UTA = '歌麿 · 酒好き · 1801〜02年ごろ'
ST_EBISU = '長喜 · 酒を味わう恵比寿と大黒 · 1794〜95年ごろ'; ST_KITCHEN = '歌麿 · 台所 · 1794〜95年ごろ'; ST_TAUE = '春英 · 田植え · 1790年代末'
ST_TURKEY = 'ホイッスラー · 七面鳥（版画）· 1880年'; ST_CAM = '丹羽桃渓 · 松と椿 · 1840年'; ST_KITANOP = '北野天神の回廊 · 1877年ごろ'
ST_HARIMA = '二代広重 · 播磨 滝野 · 1862年'; ST_RICEBOAT = '北斎 · 隅田川の米舟 · 1800〜05年ごろ'; ST_MAPLE = '春信 · 紅葉を焚いて酒を温める · 1768年ごろ'
ST_MICRO = 'パスマン · 顕微鏡 · 1750年ごろ'; ST_MICRO2 = '顕微鏡 · 19世紀初めごろ'; ST_KITANO = '狩野派 · 北野の遊楽（屏風）· 1610年代'
ST_EMAKI = '北野天神縁起絵巻（部分）· 1300年ごろ'; ST_ALBUM = '1870年代の写真'

ST_HARVEST, ST_WHEEL, ST_BRIDGE, ST_MEAL = '稲刈り・1898年ごろ', '水車・1898年ごろ', '京都の橋・1897年', '京都の家族・1897年'
ST_THRESH, ST_CANDLE, ST_RICEUS = '参考映像・ネパール', '参考映像・灯り', '参考映像・米国2020年'
S = [
 # はじめに (1-19)
 PF('hoksake', 1.0, .7, stamp=ST_HOK, text=T('猛毒のカビの仲間を', 'なぜ食べ続けてこられたのか')),
 PF('kitchen', 1.0, .8, stamp=ST_KITCHEN, text=T('カビが生えれば', '誰でも捨てる')),
 CARD('カビは', '食べ物を傷めるもの。'),
 CARD('ときには', '毒まで作り出す。'),
 CLIP('clip_meal', stamp=ST_MEAL, text=T('ところが日本の台所には', 'わざわざカビを生やした食べ物')),
 foods(),
 PF('nysake', 1.0, .8, stamp=ST_NY, text=T('味噌汁も、煮物も、晩酌も', '元は同じカビの働き')),
 mold(),
 mold(drift=1, labels=[LB('黄緑色の', LX - 100, 420), LB('ありふれたカビ', LX - 100, 490, hi=1)]),
 mold(twin=1, k='麹菌と、その親戚（模式図）'),
 mold(twin=1, toxin=1, k='麹菌と、その親戚（模式図）', labels=[LB('天然の毒の中でも', 1240, 420), LB('最も強い部類', 1240, 490, hi=1)]),
 genes(pct='99.5%', labels=[LB('およそ99.5%まで', 260, 860, s=34), LB('似ているという', 260, 910, s=30)]),
 CARD('それなのに、', '麹菌は毒を作らない。', gold=1),
 genes(broken=1, labels=[LB('どんな条件で育てても', 260, 860, s=34), LB('作らない（研究者）', 260, 910, s=30, hi=1)]),
 PF('micro2', 1.0, .7, stamp=ST_MICRO2, text=T('顕微鏡もない時代に', 'どうやって見分けたのか')),
 PF('ebisu', 1.0, .7, stamp=ST_EBISU, text=T('麹菌はなぜ', '毒を作らないのか')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 米に咲く花 (20-55)
 CH('01', '米に咲く花', '麹とは何か', B('riceboat', None, 1600, .4)),
 rice(grow=.8, labels=[LB('蒸した米・麦・大豆に', LX - 100, 860, s=34), LB('麹菌を育てたもの', LX - 100, 920, hi=1)]),
 rice(grow=1, anim=1, **{'from': .2}, labels=[LB('米に花', LX - 100, 860, hi=1, s=56), LB('こうじと読ませる字（糀）', LX - 100, 920, s=30)]),
 CLIP('clip_wheel', stamp=ST_WHEEL, text=T('米を水に漬けても', '酒にはならない')),
 brk(yeast=1, labels=[LB('大きすぎて', 300, 800), LB('酵母が食べられない', 300, 860, hi=1)]),
 rice(grow=.6, labels=[LB('そこで', LX - 100, 860), LB('麹菌の出番', LX - 100, 920, hi=1)]),
 brk(cut=1, yeast=1),
 brk(kind='protein', cut=1),
 CARD('人はその力を', '借りている。'),
 PF('maple', 1.0, .7, stamp=ST_MAPLE, text=T('甘酒を', '思い出すと')),
 CARD('砂糖を入れていないのに、', 'しっかりと甘い。'),
 brk(cut=1, labels=[LB('米のでんぷんが', 300, 300, s=34), LB('糖に変わった甘さ', 300, 360, hi=1)]),
 PF('kitchen', .85, .65, stamp=ST_KITCHEN, text=T('肉や魚が', '軟らかくなるのも麹の力')),
 CARD('麹は食べ物の', '姿そのものを変えていく。'),
 PF('st_farm', 1.0, .85, stamp=ST_ALBUM, text=T('冷蔵庫のない時代', 'ありがたい力')),
 brk(kind='protein', cut=1, labels=[LB('大豆は味噌になって', 300, 300, s=34), LB('体にやさしく、長くもつ', 300, 360, hi=1)]),
 CLIP('clip_harvest', stamp=ST_HARVEST, text=T('米は酒になり', '祝いの席を彩った')),
 PF('nysake', .9, .7, stamp=ST_NY, text=T('日々の暮らしと', '特別な日の両方を支えた')),
 MAP(EA, places=[PL(KYOTO, '日本', 1, col='gold'), PL(CHINA, '中国', -1)], note='酒造りの道は、土地ごとに違った'),
 CARD('西アジアから西では', '麦の芽の力で酒を造る。'),
 CARD('ビールが', 'そうである。'),
 MAP(EA, places=[PL(KYOTO, '日本', 1, col='gold'), PL(CHINA, '中国', -1, col='gold')], note='東の国々では、カビを使う酒造りが広がった'),
 CARD('ただし、', 'やり方は日本と少し違う。'),
 koji2(0),
 koji2(0),
 rice(grow=.9, labels=[LB('蒸した米の', LX - 100, 860), LB('1粒1粒に生やす', LX - 100, 920, hi=1)]),
 koji2(1),
 MAP(EA, places=[PL(KYOTO, '日本', 1, col='gold'), PL(CHINA, '中国', -1)], note='散麹のもとは古い中国にあったとされるが、大陸では餅麹が主流に'),
 koji2(1),
 mtl([E2024]),
 CARD('名前は', '伝統的酒造り。', gold=1),
 PF('st_men', 1.0, .8, stamp=ST_ALBUM, text=T('杜氏や蔵人が', '経験で築いた技')),
 mtl([E2006, E2024]),
 CARD('国の花が桜なら、', '国の菌は麹菌。', gold=1),
 mold(drift=1, labels=[LB('国を代表する', LX - 100, 420), LB('生き物に選ばれたカビ', LX - 100, 490, hi=1)]),
 CARD('ずいぶん', '珍しい話ではないだろうか。'),
 # 02 1300年前の濡れた飯 (56-85)
 CH('02', '1300年前の濡れた飯', '麹の歴史', BG_HA),
 MAP(KINKI, places=[PL(HARIMA, '播磨（今の兵庫県）', -1, col='gold'), PL(KYOTO, '京都', 1), PL(NARA, '奈良', 1)], note='古い手がかりは、播磨の記録に残っている'),
 PF('harima', 1.0, .7, stamp=ST_HARIMA, text=T('播磨国風土記', None)),
 otl([E713]),
 P('harimaair', None, (HM, 20000), text=T('そこに載る', 'こんな話')),
 rice(grow=.7, k='濡れてカビが生えた飯（想像の模式図）', labels=[LB('神に供えた干し飯が', LX - 100, 860), LB('濡れてカビが生えた', LX - 100, 920, hi=1)]),
 PF('ebisu', .85, .6, stamp=ST_EBISU, text=T('その飯で酒を醸し', '神に捧げて宴を開いた')),
 CARD('今からおよそ', '1300年前。', gold=1),
 CARD('普通なら', '捨てるはずの飯だった。'),
 rice(grow=.7, seed=1, k='濡れてカビが生えた飯（想像の模式図）', labels=[LB('立ちのぼる', LX - 100, 860), LB('甘い香り', LX - 100, 920, hi=1)]),
 CARD('失敗を失敗のまま', '終わらせなかった人がいた。'),
 CLIP('clip_harvest', stamp=ST_HARVEST, text=T('米は当時', 'とても貴重なもの')),
 CARD('まして', '神に供えた飯である。'),
 CLIP('clip_harvest', stamp=ST_HARVEST, text=T('あっさり捨てるわけには', 'いかなかったのかもしれない')),
 CARD('もったいないという思いが', '新しい味への扉を開いた。'),
 P('harimaair', None, (HM, 18000), text=T('遠い時代の人々が', '少し身近に')),
 CARD('このカビが今の麹菌と同じか', 'どうかはわからない。'),
 rice(grow=.5, seed=1, k='空気中のカビに頼る酒造り（模式図）', labels=[LB('空気中から', LX - 100, 860), LB('偶然落ちてきたカビ', LX - 100, 920, hi=1)]),
 otl([E713, E927]),
 otl([E713, hi_(E927)]),
 rice(grow=1, k='米の麹（模式図）', labels=[LB('よねのもやし', LX - 100, 860, hi=1, s=50), LB('米の麹を指す言葉', LX - 100, 920, s=30)]),
 rice(grow=1, green=1, k='よい麹を次の種に（模式図）', labels=[LB('出来のよい麹の一部を', LX - 100, 860), LB('次の麹の種に', LX - 100, 920, hi=1)]),
 CARD('偶然を待つのではなく、', 'よいカビを選んでつなぐ。', gold=1),
 CARD('この200年の間に、', '誰かが大きな一歩を踏み出した。'),
 PF('kitanoemaki', 1.0, .7, stamp=ST_EMAKI, text=T('鎌倉から室町へ', '麹作りは大きな商売に')),
 PF('kitano', .45, .38, stamp=ST_KITANO, text=T('北野天満宮のもとの麹座', '製造と販売を一手に')),
 PF('st_shop', 1.0, .8, stamp=ST_ALBUM, text=T('だが酒屋も', '自分で麹を作りたい')),
 otl([E713, E927, E1444]),
 P('kyotoair', None, (KM, 20000), text=T('カビをめぐって', '都を揺るがす争い')),
 PF('kitano', .35, .3, stamp=ST_KITANO, text=T('麹が生んだ', '大きな富')),
 # 03 48時間の見張り番 (86-139)
 CH('03', '48時間の見張り番', '麹作りの手順', B('kitchen', None, 1600, .4)),
 steps(0),
 CARD('炊くのではなく、', '蒸すところに意味がある。'),
 rice(core='deep'),
 rice(core='deep', labels=[LB('麹菌は水分を求めて', LX - 60, 400), LB('米の芯へ根を伸ばす', LX - 60, 460, hi=1)]),
 rice(core='surface', labels=[LB('べたついた米では', LX - 60, 400), LB('表面に広がるだけ', LX - 60, 460, hi=1)]),
 steps(1),
 mold(drift=1, k='胞子（拡大の模式図）', labels=[LB('胞子は', LX - 100, 420), LB('カビの種のようなもの', LX - 100, 490, hi=1)]),
 rice(seed=1, labels=[LB('薄い緑の煙のように', LX - 100, 860), LB('舞い落ちる', LX - 100, 920, hi=1)]),
 rice(seed=1, grow=.05, labels=[LB('まんべんなく', LX - 100, 860), LB('行き渡らせる', LX - 100, 920, hi=1)]),
 room(heat=.45),
 room(heat=.7, anim=1, **{'from': .45}, labels=[LB('育つときに', LX - 60, 400), LB('自分で熱を出す', LX - 60, 460, hi=1)]),
 room(heat=.9, anim=1, **{'from': .7}, labels=[LB('熱がこもれば', LX - 60, 400), LB('自分の熱で弱る', LX - 60, 460, hi=1)]),
 room(heat=.55, loosen=1, anim=1, **{'from': .9}, labels=[LB('夜中でも米をほぐし', LX - 60, 400), LB('熱を逃がす', LX - 60, 460, hi=1)]),
 room(heat=.15, labels=[LB('冷えすぎれば育たず', LX - 60, 400), LB('湿りすぎれば別の菌', LX - 60, 460, hi=1)]),
 room(heat=.5, labels=[LB('手のひらで温度', LX - 60, 400), LB('香りで育ち具合', LX - 60, 460, hi=1)]),
 room(heat=.5, grow=.9, hours=48, anim=1, labels=[LB('白い綿をまとった', LX - 60, 400), LB('麹になる', LX - 60, 460, hi=1)]),
 sake3(),
 sake3(1),
 sake3(0),
 PF('utasake', .85, .6, stamp=ST_UTA, text=T('麹の出来が', '酒の出来を左右する')),
 rice(grow=1, green=1, k='種にする麹（模式図）', labels=[LB('さらに難しいのが', LX - 100, 860), LB('種を作る仕事', LX - 100, 920, hi=1)]),
 rice(grow=1, green=1, anim=1, **{'from': .5}, k='種にする麹（模式図）', labels=[LB('胞子がたっぷりつくまで', LX - 100, 860), LB('長く育てる', LX - 100, 920, hi=1)]),
 seed(2),
 seed(3),
 gate(kin=1, k='ほかのカビが混じると（模式図）', labels=[LB('その種を使う', 260, 320, s=32), LB('全ての蔵に広がる', 260, 375, s=30, hi=1)]),
 steps(),
 steps(2),
 CARD('腐った麹を使えば、', 'ひと冬の仕込みが無駄になる。'),
 CARD('考えてみれば', '不思議な話である。'),
 PF('micro', .9, .7, stamp=ST_MICRO, text=T('麹菌の姿を', '誰も見たことがなかった')),
 rice(grow=1, green=1, anim=1, **{'from': .3}, labels=[LB('見えるのは', LX - 100, 860), LB('白から緑へ変わる様子', LX - 100, 920, hi=1)]),
 CARD('温度計もない。', '手のひらと鼻と舌だけ。'),
 CARD('目に見えない生き物を相手に、', 'どう手順を組み立てたのか。'),
 CARD('麹菌の安全が', '本気で疑われた時代があった。'),
 P('turkeys', [870, 1800, 0], (1450, 1250), stamp=ST_TURKEY, text=T('1960年、イギリス', '七面鳥が次々と倒れる')),
 P('turkeys', [870, 1800, 0], (1250, 1100), stamp=ST_TURKEY, text=T('餌の落花生に', 'カビが生えていた')),
 mold(twin=1, toxin=1, k='毒を作ったカビ（模式図）'),
 PF('st_men', .9, .75, stamp=ST_ALBUM, text=T('日本の醸造に関わる人々が', '青ざめた')),
 mold(twin=1, toxin=1, k='麹菌と、その親戚（模式図）', labels=[LB('麹菌と', 1240, 420), LB('そっくりの仲間', 1240, 490, hi=1)]),
 foods(),
 CLIP('clip_meal', stamp=ST_MEAL, text=T('日本の食卓そのものが', '揺らぎかねない')),
 PF('micro2', .9, .7, stamp=ST_MICRO2, text=T('各地の麹菌を集め', '1つずつ確かめる')),
 CARD('毒を作る証拠は', '見つからなかった。', gold=1),
 mtl([E1960, E2005]),
 genes(labels=[LB('およそ1万2000個の', 260, 860, s=34), LB('遺伝子', 260, 910, s=30, hi=1)]),
 genes(broken=1, labels=[LB('毒を作る遺伝子が', 260, 860, s=34), LB('壊れたり欠けたり', 260, 910, s=30, hi=1)]),
 genes(broken=1, labels=[LB('設計図の一部が残っても', 260, 860, s=34), LB('毒を組み立てられない', 260, 910, s=30, hi=1)]),
 PF('st_men', .8, .65, stamp=ST_ALBUM, text=T('醸造に関わる人々に', '大きな安心')),
 CARD('経験の言葉に、', '遺伝子という裏づけ。', gold=1),
 PF('hoksake', .9, .62, stamp=ST_HOK, text=T('海外へ味噌や醤油を', '届けるうえでも')),
 CARD('ただ、', '新しい問いも生まれた。'),
 CARD('なぜ麹菌だけが', '毒を作る力を失っているのか。', gold=1),
 th4(),
 # 04 人が選び続けたという説 (140-163)
 CH('04', '人が選び続けたという説', '説 1', B('taue2', None, 1600, .4)),
 CLIP('clip_thresh', stamp=ST_THRESH, text=T('人は生き物を', '暮らしに合う姿へ変えてきた')),
 CLIP('clip_harvest', stamp=ST_HARVEST, text=T('稲も選び続けて', '今の形に')),
 CARD('同じことが', 'カビでも起きたのではないか。'),
 rice(grow=1, k='よい麹を残す（模式図）', labels=[LB('よい香りは残し', LX - 100, 860), LB('具合の悪い麹は捨てる', LX - 100, 920, hi=1)]),
 tree(k='選び分けの筋書き（模式図）', labels=[LB('何百年もくり返し', 1300, 560, s=34), LB('毒のないカビだけが', 1300, 620, s=34, hi=1), LB('残った？', 1300, 680, s=34, hi=1)]),
 rice(grow=1, green=1, anim=1, **{'from': .2}, k='カビの世代交代（模式図）', labels=[LB('数日で', LX - 100, 860), LB('次の世代の胞子', LX - 100, 920, hi=1)]),
 CARD('稲なら1年、', '麹室なら1週間もかからない。'),
 CARD('100年続ければ、', '途方もない回数の選び分け。', gold=1),
 CARD('カビは、', '変えるのに向いた相手。'),
 mold(twin=1, k='長く考えられてきた筋書き（模式図）', rel='毒を作るカビ（祖先？）'),
 room(heat=.5, grow=.8, labels=[LB('暗く暖かい麹室で', LX - 60, 400), LB('人に守られて育つ', LX - 60, 460, hi=1)]),
 CARD('外敵と戦うための毒は、', 'もう要らなくなった？'),
 CLIP('clip_harvest', stamp=ST_HARVEST, text=T('秋の終わりの', '農家を思い浮かべる')),
 rice(grow=1, k='むしろに広げた麹（情景の模式図）', labels=[LB('土間にむしろを広げ', LX - 100, 860), LB('麹の出来を確かめる', LX - 100, 920, hi=1)]),
 rice(grow=1, green=1, k='むしろに広げた麹（情景の模式図）', labels=[LB('1つの山には首を振り', LX - 100, 860), LB('もう1つにはうなずく', LX - 100, 920, hi=1)]),
 PF('st_village', 1.0, .85, stamp=ST_ALBUM, text=T('どこが違うのか', None)),
 rice(grow=1, k='むしろに広げた麹（情景の模式図）', labels=[LB('答える代わりに', LX - 100, 860), LB('両方の香りをかがせる', LX - 100, 920, hi=1)]),
 CLIP('clip_wheel', stamp=ST_WHEEL, text=T('小さな選び分けが', '村の数だけ')),
 CARD('だが、', 'この説には大きな弱点が見つかった。', kicker='説 1 · 人が選び続けた', bg=CB('clip_wheel')),
 tree(k='82株の家系（模式図）', labels=[LB('国内5社の種麹屋から', 1300, 560, s=34), LB('82株を比べた', 1300, 620, s=34, hi=1), LB('2019年', 1300, 680, s=28)]),
 tree(k='82株の家系（模式図）', mismatch=1, labels=[LB('壊れ方と家系が', 1300, 560, s=34), LB('重ならなかった', 1300, 620, s=34, hi=1)]),
 CARD('飼いならして無毒に、', 'という見方を否定。', gold=1),
 CARD('長く信じられてきた筋書きが、', 'ここで揺らいだ。'),
 # 05 はじめから無毒の系統 (164-187)
 CH('05', 'はじめから無毒の系統', '説 2', B('taue2', None, 1500, .38)),
 mix(labels=[LB('人に出会う前から', 260, 790, s=34), LB('毒を作らなかった？', 260, 845, s=34, hi=1)]),
 mold(twin=1, k='自然の中のカビ（模式図）', rel='毒を作らない仲間もいる'),
 mix(),
 mix(labels=[LB('古い祖先同士が', 260, 790, s=34), LB('交わって分かれた', 260, 845, s=34, hi=1)]),
 mix(human=1),
 mix(human=1, labels=[LB('大まかな姿は', 260, 790, s=34), LB('人の手に渡る前に', 260, 845, s=34, hi=1)]),
 CARD('日本人がしたことは、', '毒を消すことではない。'),
 CARD('毒を持たないカビを見いだし、', '離さずにいた。', gold=1),
 CARD('変えたのではなく、', '選んで守った。', gold=1),
 CARD('似ているようで、', '話の意味は大きく変わる。'),
 CLIP('clip_riceus', stamp=ST_RICEUS, text=T('湿った夏と', '稲の実る田んぼ')),
 mold(twin=1, k='稲穂の陰のカビ（情景の模式図）', rel='毒を作るカビ'),
 mold(twin=1, toxin=1, k='稲穂の陰のカビ（情景の模式図）', labels=[LB('作るものもいれば', 1240, 420), LB('作らないものもいる', 1240, 490, hi=1)]),
 rice(seed=1, grow=.2, k='軒先の飯（情景の模式図）', labels=[LB('風に乗った胞子が', LX - 100, 860), LB('軒先の飯の上に', LX - 100, 920, hi=1)]),
 CARD('それがたまたま、', '毒を持たないほうだったら。'),
 PF('kitchen', .8, .65, stamp=ST_KITCHEN, text=T('食の歴史は', '小さな偶然から始まった？')),
 CARD('だが、', 'この説にも弱点がある。', kicker='説 2 · はじめから無毒'),
 PF('st_shop', .9, .75, stamp=ST_ALBUM, text=T('なぜそれだけが', '日本中の蔵に行き渡ったのか')),
 mold(twin=1, k='見た目はほとんど変わらない（模式図）', rel='毒のあるもの'),
 CARD('混じっていても', '気づけなかったはず。'),
 CARD('偶然の出会いだけで、', '1000年を超える安全が続くのか。'),
 room(heat=.5, grow=.6, labels=[LB('毎年どこかの蔵で', LX - 60, 400), LB('空気や道具に触れる', LX - 60, 460, hi=1)]),
 gate(kin=1, k='紛れ込む機会（模式図）'),
 # 06 灰が選んだという説 (188-214)
 CH('06', '灰が選んだという説', '説 3', B('camellia', None, 1500, .4)),
 rice(grow=.6, ash=1, k='木の灰（模式図）', labels=[LB('意外な脇役', LX - 100, 860), LB('木を燃やした灰', LX - 100, 920, hi=1)]),
 otl([E927, ev(1450, '木灰を使う技', '15世紀ごろ（研究者の見方）', 1, True)]),
 rice(grow=.6, ash=1, k='灰を混ぜた米（模式図）', labels=[LB('蒸した米に', LX - 100, 860), LB('木の灰を混ぜる', LX - 100, 920, hi=1)]),
 CARD('灰は', '一種の秘伝だった。'),
 PF('camellia', 1.0, .7, stamp=ST_CAM, text=T('椿の葉を焼いた灰', '麹菌だけが育つように')),
 gate(labels=[LB('水に溶かすと', 260, 320, s=32), LB('強いアルカリ性', 260, 375, s=32, hi=1)]),
 gate(labels=[LB('多くの雑菌は', 260, 320, s=32), LB('この環境が苦手', 260, 375, s=32, hi=1)]),
 rice(grow=1, ash=1, green=1, anim=1, **{'from': .3}, k='灰を混ぜた米（模式図）', labels=[LB('麹菌は育ち', LX - 100, 860), LB('胞子をよくつける', LX - 100, 920, hi=1)]),
 gate(labels=[LB('麹菌だけを通す', 260, 320, s=32), LB('関所', 260, 375, s=40, hi=1)]),
 PF('st_farm', .85, .7, stamp=ST_ALBUM, text=T('灰は', 'いつでも手に入るもの')),
 CLIP('clip_wheel', stamp=ST_WHEEL, text=T('洗い物にも染め物にも', '畑にも')),
 CARD('山菜のあくを抜くのにも', '灰を使う。'),
 rice(grow=.4, ash=1, k='灰を麹に（模式図）', labels=[LB('身近な灰を', LX - 100, 860), LB('麹にも試してみた', LX - 100, 920, hi=1)]),
 CARD('決して突飛な', '思いつきではない。'),
 PF('camellia', .8, .6, stamp=ST_CAM, text=T('冬の庭先で', '椿の枝を焼く')),
 rice(ash=1, k='ふるいにかけた灰（情景の模式図）', labels=[LB('白い灰をふるいにかけ', LX - 100, 860), LB('細かさを確かめる', LX - 100, 920, hi=1)]),
 rice(ash=1, grow=.1, k='灰をまぶした米（情景の模式図）', labels=[LB('湯気の中で米粒が', LX - 100, 860), LB('うっすら灰色に', LX - 100, 920, hi=1)]),
 CARD('なぜ灰を使うのか。', '昔からそうするのだ。'),
 CARD('理由は', '誰も知らない。'),
 rice(grow=1, ash=1, k='灰を入れた年（情景の模式図）', labels=[LB('灰を入れた年は', LX - 100, 860), LB('麹が腐らない', LX - 100, 920, hi=1)]),
 CARD('確かな手応えだけが', '受け継がれていった。'),
 CARD('だが、', 'この説にも弱点がある。', kicker='説 3 · 灰が選んだ'),
 mold(twin=1, k='ごく近い親戚（模式図）', rel='毒を作るカビ'),
 gate(kin=1),
 gate(kin=1, labels=[LB('灰だけで', 260, 320, s=32), LB('両者を見分けるのは難しい', 260, 375, s=32, hi=1)]),
 CARD('秘伝だったため、', '始まりの記録は乏しい。'),
 # 07 種を守った店 (215-240)
 CH('07', '種を守った店', '説 4', B('st_shop', None, 2000, .4)),
 shelf(labels=[LB('種麹屋', 1290, 420, hi=1, s=48), LB('別の名をもやし屋', 1290, 480, s=30)]),
 gate(kin=1, k='家ごとに麹をつなぐと（模式図）'),
 MAP(JAPAN, places=[PL(KYOTO, '種麹屋', 1, col='gold')], note='よい種を1か所で育て、各地の蔵へ届ける'),
 genes(labels=[LB('酒や醤油の出来を左右する', 260, 860, s=34), LB('遺伝子はほとんど変わらない', 260, 910, s=30, hi=1)]),
 CARD('種麹屋が', '大切な性質を守ってきた結果。', gold=1),
 CARD('店にとって、', '種は信用そのもの。', gold=1),
 PF('utasake', .8, .55, stamp=ST_UTA, text=T('麹が腐れば', '蔵はひと冬の酒を失う')),
 CLIP('clip_bridge', stamp=ST_BRIDGE, text=T('評判はたちまち広がる', None)),
 shelf(labels=[LB('何より大事にしたのは', 1290, 420), LB('確かさ', 1290, 490, hi=1, s=50)]),
 CARD('商いの厳しさが、', 'そのまま安全の仕組みに。'),
 PF('micro', 1.0, .78, stamp=ST_MICRO, text=T('顕微鏡の下で', '胞子をたった1つ拾い上げる')),
 shelf(pick=1, labels=[LB('力をはかり', 1290, 420), LB('優れたものだけを残す', 1290, 480, hi=1)]),
 CARD('気の遠くなるような', '仕事である。'),
 CLIP('clip_candle', stamp=ST_CANDLE, text=T('夜の種麹屋を', 'のぞいてみよう')),
 shelf(k='棚の木箱（情景の模式図）'),
 shelf(k='棚の木箱（情景の模式図）', labels=[LB('灯りを近づけ', 1290, 420), LB('緑の濃さを見比べる', 1290, 480, hi=1)]),
 shelf(pick=1, k='棚の木箱（情景の模式図）'),
 CARD('惜しいとは', '言わない。'),
 CARD('この種の先に、', '何十もの蔵の冬がかかっている。'),
 CARD('だが、', 'この説にも弱点がある。', kicker='説 4 · 種を守った店'),
 TL('種麹の商い', [1150, 1950], 100, [ev(1900, '独立した仕事に', '明治（会社の資料）', 1, True)]),
 TL('種麹の商い', [1150, 1950], 100, [ev(1900, '独立した仕事に', '明治（会社の資料）', 1), ev(1205, '麹商人の種麹', '13世紀の初め（伝え）', -1, True)]),
 CARD('始まりの時期が', 'はっきりしない。'),
 CARD('種麹屋が生まれる前から、', '人々は麹を食べていた。'),
 CARD('最も古い時代の安全は', 'この説だけでは説明できない。'),
 # 08 決着はついていない (241-261)
 CH('08', '決着はついていない', '4つの説', BG_KY),
 th4(hi=[0]),
 th4(hi=[1]),
 th4(hi=[2]),
 th4(hi=[3]),
 th4(hi=[0, 1, 2, 3]),
 ovl(0),
 ovl(2),
 ovl(3),
 ovl(),
 mtl([E2005, E2019]),
 rice(grow=.7, k='1300年前の米（模式図）', labels=[LB('今から取り出して', LX - 100, 860), LB('調べるのは難しい', LX - 100, 920, hi=1)]),
 CARD('最初の1粒に、', '何が生えていたのか。', bg=CB('clip_bridge')),
 CARD('それを見た人は、', 'もうどこにもいない。'),
 CARD('諸説あり、', 'まだ解明されていない。', gold=1),
 CARD('これが今、', '誠実に言えることの全て。'),
 CARD('1つだけ、', '忘れないでおきたいこと。'),
 CARD('安全なのは、守られてきた', '麹菌の話。', gold=1),
 CARD('家の食べ物に生えたカビは、', '何者かわからない。'),
 CARD('決して', '口にしないでください。', gold=1),
 CARD('見分けがつかないことこそ、', 'この謎の出発点。'),
 # 09 もやし屋の今 (262-305)
 CH('09', 'もやし屋の今', '種麹屋のいま', B('st_shop', None, 2000, .38)),
 shelf(),
 shop(0),
 shop(1),
 CLIP('clip_bridge', stamp=ST_BRIDGE, text=T('かつて麹座で栄えた京都', '残るのは1軒だけとされる')),
 PF('st_women', 1.0, .85, stamp=ST_ALBUM, text=T('種麹屋に生まれた人の', '思い出話')),
 CARD('子どもの頃、', '納豆を食べることを許されなかった。'),
 CARD('納豆菌は', '熱にも乾きにもとても強い。'),
 gate(kin=1, k='持ち込まれると（模式図）'),
 CLIP('clip_meal', stamp=ST_MEAL, text=T('家族の食卓まで', '麹菌を中心に')),
 MAP(JAPAN, places=[PL(KYOTO, '種麹屋', 1, col='gold')], note='10軒ほどの店が、日本中の酒蔵・味噌蔵・醤油蔵に種を届けている'),
 CARD('求められる性質は', '蔵ごとに違う。'),
 foods(),
 shelf(lib=1),
 shelf(lib=1, labels=[LB('いわば', 280, 800), LB('カビの図書館', 280, 870, hi=1, s=50)]),
 PF('st_shop', .8, .65, stamp=ST_ALBUM, text=T('麹作りの骨格は', '昔と変わらない')),
 room(heat=.5, grow=.7, labels=[LB('大事な酒の麹は', LX - 60, 400), LB('人の手で作る蔵も', LX - 60, 460, hi=1)]),
 room(heat=.5, grow=.8, loosen=1, labels=[LB('真夜中に戸を開け', LX - 60, 400), LB('米に手を差し入れる', LX - 60, 460, hi=1)]),
 room(heat=.5, grow=.8, labels=[LB('温かさと湿り気を', LX - 60, 400), LB('確かめて戸を閉める', LX - 60, 460, hi=1)]),
 otl([E713, hi_(E927), E1444]),
 PF('kitchen', .9, .75, stamp=ST_KITCHEN, text=T('味噌汁の湯気を前に', 'カビを思う人はまずいない')),
 CARD('それで', 'よいのだと思う。'),
 CARD('考えずにいられるほど安全。', 'それが長い仕事の成果。', gold=1),
 PF('st_farm', .85, .7, stamp=ST_ALBUM, text=T('家で味噌を仕込む', '光景')),
 brk(kind='protein', k='大豆と麹（模式図）', labels=[LB('大豆を煮る匂い', 300, 780, s=34), LB('家じゅうに広がる', 300, 835, hi=1)]),
 PF('st_village', .8, .65, stamp=ST_ALBUM, text=T('樽に詰めて重しを載せ', 'あとは待つ')),
 CARD('母の味噌、祖母の味噌。', 'それぞれに違う味。', bg=CB('clip_meal')),
 PF('st_women', .8, .65, stamp=ST_ALBUM, text=T('そんな冬の日を', '覚えているかたも')),
 mold(twin=1, k='紙一重（模式図）', rel='毒を作るカビ'),
 CARD('名もない人々が', '1000年以上も踏み外さずに。', gold=1, bg=CB('clip_harvest')),
 PF('nysake', .8, .6, stamp=ST_NY, text=T('すごいと声高に', '言う必要はない')),
 CLIP('clip_meal', stamp=ST_MEAL, text=T('今朝の味噌汁が', 'いつも通りおいしかった')),
 CARD('それだけで、', '十分に伝わること。'),
 th4('あなたはどの説？'),
 th4('あなたはどの説？', hi=[0]),
 th4('あなたはどの説？', hi=[1]),
 th4('あなたはどの説？', hi=[2]),
 th4('あなたはどの説？', hi=[3]),
 COMMENT('あなたのお考えを', 'コメント欄でお聞かせください'),
 COMMENT('味噌や甘酒の思い出も', '楽しみにお待ちしています'),
 PF('hoksake', .8, .55, stamp=ST_HOK, text=T('蓋を開けるとき', '香りを少しだけ深く')),
 rice(grow=1, green=1, labels=[LB('目に見えない生き物と人の', LX - 100, 860), LB('長い時間が溶け込む', LX - 100, 920, hi=1)]),
 COMMENT('高評価とチャンネル登録', '次の物語をつむぐ力になります'),
 CARD('それではまた、', '次の謎で。', bg=B('kyotoair', None, 22000, .4)),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
CHK = {20: '01', 56: '02', 86: '03', 140: '04', 164: '05', 188: '06', 215: '07', 241: '08', 262: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'koji'}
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
artists = sorted({re.sub(r'^(画像|写真)：(.*?)・.*', r'\2', c) for c in used if '：' in c and '・' in c and not c.startswith('画像：メトロ')})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '毒を作らない麹菌の謎', 'title_en': 'Koji: The Mold That Makes No Poison', 'chapter_label': 'CHAPTER',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '浮世絵・絵画・版画・顕微鏡・写真　' + '、'.join(artists) + 'ほか（メトロポリタン美術館、シカゴ美術館のオープンアクセス、CC0）',
                   '写真は Stillfried & Co.「Views and Costumes of Japan」（1870年代）より。浮世絵・絵画・写真は参考の資料で、麹作りの現場そのものではありません',
                   '映像　ガブリエル・ヴェール、コンスタン・ジレル（リュミエール社、1897〜99年）ほか（パブリックドメイン／CC0、Wikimedia Commons）。映像は参考の資料で、麹作りの現場ではありません',
                   '音声　VOICEVOX:青山龍星',
                   '米粒と麹菌・でんぷんの分解・カビの姿・遺伝子・麹室・灰・家系・種麹の棚の図は、台本をもとにした模式図です。色や形は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
