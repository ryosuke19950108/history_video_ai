#!/usr/bin/env python3
"""Scene assignment for 世界最古の落とし穴 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of script.txt, in order → scenes.json. Layouts: index.html `L.*`
(section / grid / valley / clip are this film's additions; clip plays a short public-domain / CC0 film clip).
Owner's notes for this film (2026-11-28): brighter picture, pictures that match each sentence, more photos and footage."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from say import say

# places (lat, lon): GSI place-name search (msearch.gsi.go.jp) and the aerials themselves
SAKAI = [30.4751, 130.9081]; TANE = [30.55, 130.97]; HATSU = [35.1257, 138.9343]; MISHIMA = [35.118, 138.918]; NOJIRI = [36.826, 138.215]
P_TANE = [30.60, 130.98]; P_SHIZ = [35.0, 138.4]; P_MIYA = [32.1, 131.4]; P_KAGO = [31.56, 130.56]; P_KANA = [35.45, 139.3]; P_IWA = [36.40, 139.29]
P_NOJ = [36.83, 138.21]; P_AICHI = [35.08, 137.70]; P_KOCHI = [33.56, 133.53]; P_MISHIMA = [35.12, 138.92]
GSI_KEYS = ('tane_z11', 'sakai_z16', 'sakai_z14', 'hatsune_z16', 'hakone_z13', 'nojiri_z14', 'iwajuku_z15', 'tnsc_z15')
PHOTO = {}   # filled from SOURCES.jsonl (Wikimedia Commons, public domain / CC0 only)
for l in open('SOURCES.jsonl', encoding='utf-8'):
    r = json.loads(l)
    if r['source'].startswith('Wikimedia'): PHOTO[r['name'].split('/')[-1].rsplit('.', 1)[0]] = r['credit'].replace('Public domain', 'パブリックドメイン')
A = json.load(open('assets.json', encoding='utf-8')) if os.path.exists('assets.json') else {}
NE = '出典：Natural Earth（地図データ、パブリックドメイン）'
JP = {'c': [33.6, 135.0], 'w': 17}; JPK = {'c': [31.2, 131.0], 'w': 6.5}; JPC = {'c': [35.3, 137.0], 'w': 9}

def MAP(view, **kw): return {'layout': 'map', 'view': view, 'source': NE, **kw}
def P(img, at=None, span=(1500, 1350), fb=None, **kw): return {'layout': 'photo', 'img': img, 'at': at, 'span': list(span), 'fb': fb, **kw}
def CLIP(key, fb, start=0, **kw): return {'layout': 'clip', 'clip': key, 'start': start, 'fb': fb, **kw}
def T(kicker=None, title=None, number=None, unit=None, caption=None, **kw): return {k: v for k, v in dict(kicker=kicker, title=title, number=number, unit=unit, caption=caption, **kw).items() if v is not None}
def CARD(*lines, bg=None, **kw): return {'layout': 'card', 'lines': list(lines), 'bg': bg, **kw}
def CH(num, title, sub, bg): return {'layout': 'chapter', 'num': num, 'title': title, 'sub': sub, 'bg': bg}
def BARS(kicker, items, bg=None, **kw): return {'layout': 'bars', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def CALC(kicker, rows, bg=None, **kw): return {'layout': 'calc', 'kicker': kicker, 'rows': rows, 'bg': bg, **kw}
def ROWS(kicker, rows, bg=None, **kw): return {'layout': 'rows', 'kicker': kicker, 'rows': [r if isinstance(r, dict) else {'k': r[0], 'v': r[1] if len(r) > 1 else '', 'hi': len(r) > 2} for r in rows], 'bg': bg, **kw}
def THEO(kicker, items, bg=None, **kw): return {'layout': 'theories', 'kicker': kicker, 'items': items, 'bg': bg, **kw}
def COMMENT(text, sub=None, bg=None): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
def TL(kicker, axis, step, events, **kw): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': 'ago', 'bg': kw.pop('bg', None), **kw}
def HT(kicker, items, **kw): return {'layout': 'heights', 'kicker': kicker, 'items': items, 'bg': kw.pop('bg', None), **kw}
def B(img, at, span, a=.38): return {'img': img, 'at': at, 'span': span, 'a': a}
def ctr(k): return [A[k]['w'] / 2, A[k]['h'] / 2, 0] if k in A else None
def AI(*lines, n=None, **kw): return CARD(*lines, kicker='AIの判定' + (' · 検証' + str(n) if n else ''), **kw)
def ASK(n, bg=None): return CARD('AIの判定は、', 'こうでした。', kicker='検証' + str(n), bg=bg)

# backdrops by topic (only where the picture is about the sentence)
BG_SAKAI = B('sakai_z16', SAKAI, 1800); BG_TANE = B('tane_z11', TANE, 60000); BG_HATSU = B('hatsune_z16', HATSU, 1800); BG_FOREST = B('forest', None, 1800)
BG_TRAP = B('boar_trap', None, 1500); BG_TOOLS = B('tools', None, 1800); BG_BOAR = B('boar_fj', None, 2600, .3)

# soil section (schematic): the pit was dug into the ground between two volcanic ash layers
LAYERS = [{'label': '今の地面', 'h': 46, 'col': '#4A3A26'},
          {'label': '種4火山灰', 'sub': 'およそ3万5000年前', 'h': 70, 'col': '#8E8268', 'ash': 1},
          {'label': '穴を掘った地面', 'h': 190, 'col': '#5A4028'},
          {'label': '古い火山灰', 'sub': 'およそ4万5000年前', 'h': 60, 'col': '#7E745E', 'ash': 1},
          {'label': 'さらに下の地層', 'h': 110, 'col': '#3A2C1E'}]
def SEC(**kw): return {'layout': 'section', 'mode': 'layers', 'kicker': kw.pop('kicker', '立切遺跡の地層（模式図）'), 'layers': LAYERS, 'bg': None, **kw}
def PITS(items, **kw): return {'layout': 'section', 'mode': 'pits', 'kicker': kw.pop('kicker', '穴の大きさ（同じ縮尺の模式図）'), 'items': items, 'bg': None, **kw}
TANE_PIT = {'label': '種子島', 'sub': '直径1m · 深さ1m', 'w': 1, 'd': 1, 'shape': 'trumpet'}

# the spine: four candidates × four measures, 5 points each
SC = {'0,0': 4, '0,1': 1, '0,2': 3, '0,3': 3, '1,0': 1, '1,1': 2, '1,2': 1, '1,3': 1, '2,0': 2, '2,1': 2, '2,2': 3, '2,3': 3, '3,0': 3, '3,1': 4, '3,2': 4, '3,3': 4}
def cells(*keys): return {k: SC[k] for k in keys}
ROW = lambda r: [f'{r},{j}' for j in range(4)]
DONE0 = ROW(0); DONE1 = DONE0 + ROW(1); DONE2 = DONE1 + ROW(2)
def GRID(have, new=(), hi=None, **kw): return {'layout': 'grid', 'cells': cells(*have, *new), 'new': list(new), 'hi': hi, 'bg': None, **kw}
CANDS = [{'n': '1', 'name': '蓄えの穴', 'note': '食べ物を蓄えた'}, {'n': '2', 'name': '大きな獣', 'note': 'ナウマンゾウなど'}, {'n': '3', 'name': 'シカ', 'note': '列で群れを待つ'}, {'n': '4', 'name': 'イノシシ', 'note': '近い時代まで使われた'}]
def cands(hi=None, k=4): return THEO('穴の正体 · 4つの候補', [dict(c, hi=(i == hi)) for i, c in enumerate(CANDS[:k])])
RULES = [('物差し 1', '穴の形と大きさ'), ('物差し 2', '穴の並びと場所'), ('物差し 3', 'まわりの自然'), ('物差し 4', '一緒に出た道具と暮らしの跡')]
def rules(n, hi=None): return ROWS('4つの物差し · 各5点', [(k, v, True) if i == hi else (k, v) for i, (k, v) in enumerate(RULES[:n])])
WEAK = [('弱点 1', '決め手の骨が出ていない'), ('弱点 2', '深さは1mほどしかない'), ('弱点 3', '「世界最古」は鹿児島県の表現'), ('弱点 4', '点数はAIと私たちの目安')]
def weak(n, hi): return ROWS('この結論の弱いところ', [(k, v, True) if i == hi else (k, v) for i, (k, v) in enumerate(WEAK[:n])])
PREF = [{'at': P_SHIZ, 'label': '静岡県 255基', 'side': 1, 'col': 'gold', 'big': 1}, {'at': P_MIYA, 'label': '宮崎県 49基', 'side': 1},
        {'at': P_KAGO, 'label': '鹿児島県 47基', 'side': -1}, {'at': P_KANA, 'label': '神奈川県 39基', 'side': 1, 't': 1.2}]
TANE_PL = {'at': P_TANE, 'label': '種子島', 'side': 1, 'col': 'gold'}
TL_KYU = TL('旧石器時代（静岡県の資料）', [-40000, -10000], 5000, [{'y': -38000, 'label': '始まり', 'sub': '3万8000年前', 'side': 1}, {'y': -14000, 'label': '終わり', 'sub': '1万4000年前', 'side': 1}],
            spans=[{'from': -38000, 'to': -14000, 'label': '旧石器時代'}])
TL_TANE = TL('人の跡と、最古の穴', [-40000, -32000], 1000, [{'y': -38000, 'label': '人の跡が現れる', 'sub': '3万8000年前', 'side': 1}, {'y': -35000, 'label': '立切の落とし穴', 'sub': '3万5000年前', 'side': -1, 'hi': True}],
             spans=[{'from': -38000, 'to': -35000, 'label': 'わずか3000年', 'hi': True}])
TL_600 = TL('立切遺跡のいちばん古い地層（佐野勝宏さんたちの計算）', [-35400, -34200], 200, [{'y': -35100, 'label': '始まり', 'sub': 'およそ3万5100年前', 'side': 1}, {'y': -34500, 'label': '終わり', 'sub': 'およそ3万4500年前', 'side': 1}],
            spans=[{'from': -35100, 'to': -34500, 'label': '600年', 'hi': True}])

S = [
 # 0 はじめに
 P('sakai_z16', SAKAI, (1600, 1300), text=T('3万5000年前', '世界最古とされる落とし穴')),
 P('tools', fb=CARD('獲物に向ける槍の先が', 'ほとんど出てこない。', bg=BG_SAKAI), text=T('立切遺跡（鹿児島県 種子島）', '槍の先が出てこない')),
 P('tane_z11', TANE, (90000, 80000), text=T('鹿児島県 · 種子島', '土器もない旧石器時代')),
 CLIP('clip_deer', fb=P('naumann', fb=CARD('獣を追って、', '移り住む暮らし。')), stamp='参考映像：北米のシカの仲間（エルク）', text=T('教科書の旧石器時代', '獣を追って移り住む')),
 SEC(show=3, pits=True, pit_at=.3, kicker='持ち運べない仕掛け（模式図）'),
 SEC(show=3, pits=True, pit_at=0, hi=2, kicker='穴は何を待っていたのか'),
 CARD('15年以上たった今も、', '決着がついていない。', kicker='2006〜2007年度にまとまって発見', bg=BG_SAKAI),
 MAP(JP, places=[TANE_PL] + [dict(p, t=.6 + i * .2) for i, p in enumerate(PREF)], note='旧石器時代の落とし穴 · 全国402基（2022年3月末）'),
 cands(),
 CARD('教科書の常識を', '揺さぶる答え。', kicker='AIの判定は最後に'),
 COMMENT('あなたの予想は？', '動画を見る前に、コメント欄へ一言'),
 THEO('穴が待っていたのは？', [{'n': '?', 'name': 'シカ'}, {'n': '?', 'name': 'イノシシ'}, {'n': '?', 'name': '巨大なゾウ'}]),
 COMMENT('最後に答え合わせ', 'AIの答えと比べてみてください'),
 # 1 旧石器時代と種子島
 CARD('旧石器時代と種子島を', '駆け足でおさらい。', kicker='まずは'),
 CARD('日本の旧石器時代は、', '戦後に分かった。', kicker='1946年まで', bg=None),
 P('aizawa', fb=CARD('1946年 群馬県の岩宿', '相沢忠洋が石器を見つける'), text=T('1946年 · 群馬県 岩宿', '相沢忠洋が石器を見つける')),
 TL('日本の歴史がさかのぼる', [-40000, 0], 10000, [{'y': -35000, 'label': '何万年も前へ', 'side': 1, 'hi': True}, {'y': 0, 'label': '1949年の発掘', 'sub': '岩宿遺跡', 'side': -1}]),
 TL_KYU,
 P('tools', fb=CARD('石を打ち欠いて作った道具で、', '小さな集団で暮らした。'), text=T('打ち欠いて作った石の道具', '小さな集団の暮らし')),
 P('naumann', fb=CARD('ナウマンゾウやオオツノジカを', '追って移り住む。'), stamp='ナウマンゾウ', text=T('教科書の旧石器人', 'ナウマンゾウを追って')),
 MAP(JPK, places=[TANE_PL, {'at': [31.4, 130.6], 'label': '九州本土', 'side': -1}], note='九州本土の南 およそ40km'),
 P('gun', fb=CARD('1543年', '鉄砲が伝わった島。', bg=BG_TANE), text=T('1543年', '鉄砲が伝わった島')),
 P('rocket', fb=P('tnsc_z15', [30.40, 130.97], (6000, 5200), stamp='種子島宇宙センター付近'), stamp='種子島宇宙センター', text=T('今の種子島', 'ロケットの発射場がある島')),
 P('sakai_z14', SAKAI, (9000, 8000), rings=[{'at': SAKAI, 'r': 40, 'label': '立切遺跡', 'sub': '中種子町 坂井', 'side': 1, 'col': 'gold'}]),
 P('sakai_z16', SAKAI, (2600, 2200), text=T('1998〜2000年', '町の教育委員会が発掘')),
 P('sakai_z16', SAKAI, (2200, 1900), text=T('2006〜2007年度', '国道58号の工事の前に')),
 P('sakai_z16', SAKAI, (1800, 1500), text=T('大津保畑地区', None, '12', '基', '丸い穴がまとまって')),
 PITS([TANE_PIT], ppm=260, gy=380, m_ticks=1, kicker='大津保畑の穴（模式図）'),
 PITS([dict(TANE_PIT, sub='口がラッパのように開き、底は丸い', hi=True)], ppm=260, gy=380, m_ticks=1, kicker='大津保畑の穴（模式図）'),
 P('uenohara', fb=CARD('上野原縄文の森の解説', '（鹿児島県）'), text=T('鹿児島県', '上野原縄文の森の解説')),
 P('tephra', fb=CARD('なぜ3万5000年も前と', '分かるのか。', kicker='年代の決め手'), stamp='火山灰の層（ハワイ・マウイ島の例）', text=T('年代の決め手', 'なぜ3万5000年前と分かるのか')),
 SEC(show=3, pits=True, pit_at=.2, lid=True, hi=1, kicker='決め手は火山灰（模式図）'),
 SEC(show=3, pits=True, pit_at=0, lid=True, hi=1),
 SEC(show=3, pits=True, pit_at=0, lid=True, kicker='手がかりは、もう1枚'),
 SEC(show=5, pits=True, pit_at=0, lid=True, hi=3),
 SEC(show=5, pits=True, pit_at=0, lid=True, bracket=[1, 3], br_label='1万年', br_at=.3),
 P('sakai_z16', SAKAI, (3200, 2800), text=T('その後の調査', '周りの広い範囲からも')),
 P('sakai_z16', SAKAI, (2400, 2000), text=T('文化庁の説明 · いちばん古い地層', None, '24', '基', '落とし穴')),
 P('sakai_z14', SAKAI, (12000, 10000), text=T('2022年11月10日', '国の史跡に指定'), rings=[{'at': SAKAI, 'r': 30, 'label': '立切遺跡', 'side': 1, 'col': 'gold'}]),
 ROWS('呼びかたの違い', [('鹿児島県の資料', '世界最古の落とし穴', True)]),
 ROWS('呼びかたの違い', [('鹿児島県の資料', '世界最古の落とし穴'), ('文化庁の説明', '日本列島でも最古級', True)]),
 CARD('今知られている中で、', 'とびきり古い穴。', bg=BG_SAKAI),
 TL_TANE,
 dict(TL_TANE),
 CARD('落とし穴は、', '旧石器時代の暮らしと合わない？', kicker='大きな謎'),
 SEC(show=3, pits=True, pit_at=.2, kicker='動かせない · 何日も待つ'),
 CARD('移り住む人々が、', 'なぜ動かせない仕掛けを？'),
 CARD('長いあいだ', '研究者を悩ませてきた。'),
 CARD('種子島だけの', '話ではなかった。'),
 MAP(JP, places=[TANE_PL], note='静岡県の公式資料'),
 MAP(JP, places=[TANE_PL] + [dict(p, t=.4 + i * .2) for i, p in enumerate(PREF)], note='全国402基（2022年3月末まで）'),
 BARS('旧石器時代の落とし穴 · 都道府県別', [{'label': '静岡県', 'value': 255, 'text': '255基', 'hi': True}, {'label': '宮崎県', 'value': 49, 'text': '49基'}], max=260, note='出典：静岡県の資料（2022年3月末まで）'),
 BARS('旧石器時代の落とし穴 · 都道府県別', [{'label': '静岡県', 'value': 255, 'text': '255基'}, {'label': '宮崎県', 'value': 49, 'text': '49基'}, {'label': '鹿児島県', 'value': 47, 'text': '47基', 'hi': True}], max=260, note='海外では発見例がない（同じ資料）'),
 BARS('落とし穴の数', [{'label': '旧石器時代', 'value': 402, 'text': '402基', 'col': 'teal'}, {'label': '縄文時代', 'value': 1000000, 'text': '100万基以上（推定）', 'hi': True}], max=1000000),
 ROWS('推定した人', [('佐藤宏之さん（東京大学）', '2002年の論文')]),
 CALC('比べると', [['1,000,000 ÷ 402', '≒ 2500'], ['旧石器時代の穴', '2500ぶんの1にも届かない']], dt=.9),
 CARD('この穴は、', 'いったい何だったのか。', bg=BG_SAKAI),
 cands(k=0),
 cands(0, 1),
 cands(0, 1),
 cands(1, 2),
 cands(3, 4),
 PITS([{'label': '蓄えの穴（フラスコ形）', 'sub': '口が狭く中が広い', 'w': 1.1, 'd': 1.1, 'shape': 'flask', 'hi': True}], ppm=260, gy=380, kicker='候補1の根拠 · 穴の形'),
 P('naumann', fb=CARD('教科書の旧石器人の姿に', 'ぴったり合う。'), stamp='ナウマンゾウ', text=T('候補2の根拠', '教科書の旧石器人の姿')),
 {'layout': 'valley', 'mode': 'row', 'kicker': '候補3の根拠 · 静岡の穴は長い列（模式図）', 'count': '列になって並ぶ', 'bg': None},
 P('boar_trap', fb=CARD('近い時代まで使われた', 'イノシシ用の穴。'), text=T('候補4の根拠', 'イノシシ用の落とし穴')),
 CARD('決め手になる', '獲物の骨がない。', kicker='決着がつかない理由'),
 ROWS('穴の中から', [('獲物の骨', '報告は確認できず', True)]),
 P('tephra', fb=SEC(show=5, hi=2, kicker='火山灰の土 · 酸性が強い（模式図）'), stamp='火山灰の層（マウイ島の例）', text=T('日本の火山灰の土', '酸性が強く骨が残りにくい')),
 P('tools', fb=CARD('残っているのは、', '穴と石器だけ。'), text=T('残っているもの', '穴そのものと石器')),
 CARD('AIに守ってもらった', '2つのルール。', kicker='ルール'),
 CARD('4つの候補すべてに、', '同じ物差しを当てる。', kicker='ルール 1'),
 rules(3),
 rules(4, 3),
 GRID([], kicker='採点表 · 各5点・合計20点'),
 CARD('公的な資料と論文の', '数字だけを使う。', kicker='ルール 2'),
 CARD('点数は目安。', '根拠の資料名はその都度。', kicker='ルール 2'),
 cands(),
 GRID([]),
 GRID([]),
 CH('01', '蓄えの穴', '検証1', BG_FOREST),
 CARD('苦しまぎれの説では', 'ない。', kicker='検証1 · 蓄えの穴'),
 ROWS('佐藤宏之さんの論文', [('研究の初めのうち', '蓄えの穴という説が有力', True)]),
 PITS([{'label': 'フラスコ形の穴', 'sub': '口が狭く中が広い（縄文時代）', 'w': 1.1, 'd': 1.1, 'shape': 'flask', 'hi': True}], ppm=260, gy=380, kicker='縄文時代の遺跡（模式図）'),
 P('acorns', fb=CARD('木の実を蓄えた穴として', '知られる形。'), text=T('木の実を蓄えた', 'フラスコ形の穴')),
 PITS([dict(TANE_PIT, sub='筒形かフラスコ形（文化庁）'), {'label': 'フラスコ形', 'sub': '縄文時代', 'w': 1.1, 'd': 1.1, 'shape': 'flask'}], ppm=230, gy=400, gap=600),
 CLIP('clip_forest', fb=P('forest', fb=CARD('シイやカシが', '茂る森。')), text=T('3万5000年前の遺跡のまわり', 'シイやカシの森')),
 P('forest', fb=CARD('地層の木や植物の', '分析から復元。'), text=T('地層に残った木や植物', '分析から復元')),
 P('acorns', fb=CARD('秋になれば、', 'どんぐりはいくらでも。'), text=T('秋の森', 'どんぐりはいくらでも')),
 {'layout': 'valley', 'kicker': '立切遺跡 · 穴の場所（模式図）', 'show': [], 'bg': None},
 {'layout': 'valley', 'kicker': '立切遺跡 · 穴の場所（模式図）', 'show': ['pits'], 'hi': 'pits', 'bg': None},
 {'layout': 'valley', 'kicker': '立切遺跡 · 穴の場所（模式図）', 'show': ['pits', 'fires'], 'pits_at': 0, 'hi': 'fires', 'bg': None},
 {'layout': 'valley', 'kicker': '暮らしの場と穴の場（模式図）', 'show': ['pits', 'fires'], 'pits_at': 0, 'fires_at': 0, 'bg': None},
 CARD('蓄えの穴なら、', '暮らしの場のすぐそばに。', kicker='ところが'),
 CARD('大事な食べ物を、', 'なぜ谷の向こうに？'),
 ROWS('穴の中から', [('蓄えた木の実', '報告は確認できず', True)]),
 ASK(1),
 AI('形は蓄えの穴に似ているが、', '場所が合わない。', n=1),
 GRID([], new=['0,0', '0,1'], hi=0, total=False),
 GRID(['0,0', '0,1'], new=['0,2', '0,3'], hi=0, total_at=1.4),
 CARD('形だけなら有力でも、', '場所で大きく点を落とした。', kicker='蓄えの穴 · 11点'),
 GRID(DONE0, hi=1, kicker='ここまで · 次は大きな獣'),
 # 2 大きな獣
 CH('02', '大きな獣', '検証2', None),
 CLIP('clip_elephant', fb=P('naumann', fb=CARD('大きな獣を', '大勢で囲む。')), text=T('旧石器時代のイメージ', '大きな獣を大勢で囲む')),
 P('lake_nojiri', fb=P('nojiri_z14', NOJIRI, (9000, 8000)), text=T('長野県 · 野尻湖', 'ゾウの化石と人の道具')),
 ROWS('春成秀爾さんの論文（2001年）', [('考古学者', '春成秀爾さん')]),
 TL('大きな獣を相手にした暮らし（春成秀爾さん）', [-40000, -20000], 5000, [{'y': -28000, 'label': 'およそ2万8000年前まで', 'side': 1}], spans=[{'from': -40000, 'to': -28000, 'label': '大きな獣の時代'}]),
 TL('大きな獣を相手にした暮らし（春成秀爾さん）', [-40000, -20000], 5000, [{'y': -28000, 'label': 'およそ2万8000年前まで', 'side': 1}, {'y': -35000, 'label': '種子島の穴', 'side': -1, 'hi': True}], spans=[{'from': -40000, 'to': -28000, 'label': '大きな獣の時代'}]),
 P('naumann', fb=CARD('巨大な獣が', '穴に落ちる場面。'), stamp='ナウマンゾウ', text=T('いちばん分かりやすい説', '巨大な獣が落ちる穴')),
 CARD('掘り出した土の量を', '計算する。', kicker='AIの計算'),
 CALC('穴1基の体積（筒と考える）', [['0.5 × 0.5 × 3.14 × 1 m', '≒ 0.79 m³'], ['', 'およそ790リットル']]),
 CALC('風呂にすると（1杯 200リットル）', [['790 ÷ 200', '≒ 4杯']]),
 CALC('24基を合わせると', [['790 × 24', '≒ 1万9000リットル'], ['風呂にして', '94杯ぶんほど']]),
 CARD('巨大な獣を待つ穴として', 'は、どうか。', kicker='金属の道具がない時代の大仕事'),
 PITS([dict(TANE_PIT, sub='深さ1m'), {'label': 'ナウマンゾウの肩', 'sub': '1m90cm〜2m80cm', 'up': 2.8, 'uw': 2.6}], ppm=150, gy=640, gap=700, m_ticks=1, kicker='同じ縮尺（模式図）'),
 PITS([dict(TANE_PIT, sub='深さ1m', hi=True), {'label': '小さめのゾウでも', 'sub': '肩の高さ 1m90cm', 'up': 1.9, 'uw': 2.2}], ppm=150, gy=640, gap=700, m_ticks=1, kicker='同じ縮尺（模式図）'),
 PITS([dict(TANE_PIT, sub='直径1m', hi=True), {'label': 'ゾウの足', 'sub': '1本入る程度', 'up': 1.0, 'uw': .5}], ppm=150, gy=640, gap=700, m_ticks=1, kicker='同じ縮尺（模式図）'),
 CARD('大人の背丈ほどの相手に、', 'ひざ下までの水たまり。'),
 CARD('足を取られて', '動けなくなる仕掛け？', kicker='考えることはできる'),
 ROWS('そうした使われかた', [('示す跡', '報告は確認できず', True)]),
 CARD('もっと大きな問題は、', '道具のほうにあった。'),
 P('tools', fb=CARD('立切遺跡と横峯遺跡の', '古い地層。'), text=T('文化庁の説明', '立切遺跡と横峯遺跡')),
 CARD('槍先のような道具が、', 'ほとんど認められない。', kicker='文化庁の説明', gold=1),
 ROWS('出てくる道具（文化庁の説明）', [('たたく石', ''), ('すりつぶす石', ''), ('木を切る石の斧', '')]),
 CARD('槍がなければ、', '手が出せない。'),
 ROWS('この時代の種子島から', [('大きな獣の骨', '報告は確認できず', True)]),
 ASK(2),
 AI('穴は小さすぎ、槍もない。', '大きな獣を待つ穴とは考えにくい。', n=2),
 GRID(DONE0, new=['1,0', '1,1'], hi=1, total=False),
 GRID(DONE0 + ['1,0', '1,1'], new=['1,2', '1,3'], hi=1, total_at=1.4),
 CARD('教科書の場面は、', 'この島の穴には当てはまらない。', kicker='大きな獣 · 5点'),
 GRID(DONE1, hi=2, kicker='ここまで · 次はシカ'),
 # 3 シカ
 CH('03', 'シカ', '検証3 · 舞台は静岡県へ', B('hakone_z13', [35.15, 138.98], 30000)),
 P('hatsune_z16', HATSU, (2400, 2000), stamp='三島市 · 初音ヶ原遺跡のあたり', text=T('全国の6割以上が静岡県', '初音ヶ原遺跡')),
 P('hakone_z13', [35.15, 138.98], (28000, 24000), rings=[{'at': MISHIMA, 'r': 40, 'label': '三島市', 'side': -1, 'col': 'gold'}], text=T('1987年に調査開始', '箱根の西のふもと')),
 PITS([TANE_PIT, {'label': '初音ヶ原', 'sub': '直径1m40cm · 深さ1m36cm', 'w': 1.4, 'd': 1.36, 'hi': True}], ppm=230, gy=380, gap=640, m_ticks=1),
 TL('初音ヶ原の穴の年代（資料による）', [-36000, -24000], 2000, [{'y': -30000, 'label': '3万年前', 'side': 1}, {'y': -27000, 'label': '2万7000年前', 'side': -1}]),
 {'layout': 'valley', 'mode': 'row', 'kicker': '初音ヶ原遺跡（模式図）', 'count': '調査した範囲だけで60基', 'bg': None},
 {'layout': 'valley', 'mode': 'row', 'kicker': '初音ヶ原遺跡（模式図）', 'count': '推定 100基以上', 'len': '150m以上の列', 'bg': None},
 {'layout': 'valley', 'mode': 'row', 'kicker': '初音ヶ原遺跡（佐藤宏之さんの考え · 模式図）', 'count': '穴と穴を柵でつなぐ', 'fence': True, 'fence_at': .2, 'bg': None},
 {'layout': 'valley', 'mode': 'row', 'kicker': '初音ヶ原遺跡（佐藤宏之さんの考え · 模式図）', 'count': '柵に沿って穴へ', 'fence': True, 'fence_at': 0, 'arrow': '尾根を歩いてきた獣', 'arrow_at': .2, 'bg': None},
 ROWS('初音ヶ原の調査', [('それまで', '蓄えの穴'), ('調査のあと', '落とし穴', True)]),
 ROWS('落とし穴とされた理由', [('並び', '地形に沿って並ぶ'), ('埋め戻し', '人が埋め戻した跡がない', True)]),
 CLIP('clip_deer', fb=P('deer', fb=P('mageshika', fb=CARD('群れで動く獣に', '向いている。'))), stamp='参考映像：北米のシカの仲間（エルク）', text=T('列に並ぶ穴', '群れで動く獣に向く')),
 MAP({'c': [38.5, 138.5], 'w': 20}, places=[{'at': [43.0, 142.5], 'label': '北海道', 'side': 1}, {'at': [40.6, 141.0], 'label': '東北北部', 'side': 1}], note='縄文時代 · 細長い溝の形の穴が数十基も列に'),
 P('deer', fb=P('mageshika', fb=CARD('シカを主な相手にした', '仕掛け。')), text=T('佐藤宏之さんの見かた', 'シカを主な相手に')),
 CARD('列といえばシカ。', '旧石器時代の穴もシカ？'),
 CARD('種子島の記録を', '横に並べると。', kicker='ところが', bg=BG_SAKAI),
 P('uenohara', fb=CARD('種子島の穴は、', '静岡の穴とは違う。'), text=T('上野原縄文の森の解説', '静岡の穴とは違う')),
 {'layout': 'valley', 'kicker': '種子島 · 浅い谷の形に沿って（模式図）', 'show': ['pits'], 'hi': 'pits', 'bg': None},
 {'layout': 'valley', 'kicker': '斜面の上から下へ数基ずつ（文化庁 · 模式図）', 'show': ['pits'], 'pits_at': 0, 'hi': 'pits', 'pit_label': '数基ずつまとまって', 'bg': None},
 ROWS('穴の並び', [('静岡', '長い列'), ('種子島', '小さなかたまり', True)]),
 ROWS('穴の形', [('縄文時代のシカ用', '細長い溝'), ('種子島', '24基すべて円形', True)]),
 CARD('2つの遺跡の穴の体積を', '比べる。', kicker='AIの計算'),
 CALC('穴1基の体積（筒と考える）', [['初音ヶ原', 'およそ2100リットル'], ['種子島', 'およそ790リットル'], ['', '2倍半を超える']], dt=.6),
 PITS([TANE_PIT, {'label': '初音ヶ原', 'sub': 'およそ2100リットル', 'w': 1.4, 'd': 1.36, 'hi': True}], ppm=230, gy=380, gap=640, m_ticks=1, kicker='同じ落とし穴でも（模式図）'),
 ASK(3),
 AI('静岡の列ならシカは有力。', '列でない種子島には当てはめられない。', n=3),
 GRID(DONE1, new=['2,0', '2,1'], hi=2, total=False),
 P('mageshika', [814, 1720, 0], (1590, 1450), fb=P('deer', fb=CARD('シカは森にも草地にも。', '今の種子島にもいる。')), text=T('マゲシカ（種子島）', '森にも草地にもすむ')),
 GRID(DONE1 + ['2,0', '2,1'], new=['2,2', '2,3'], hi=2, total_at=1.4),
 CARD('静岡で生まれた答えは、', '種子島では首位に立てない。', kicker='シカ · 10点'),
 GRID(DONE2, hi=0, kicker='ここまで'),
 GRID(DONE2, hi=0, kicker='首位はまだ「落とし穴ではない」説'),
 GRID(DONE2, hi=3, kicker='最後の候補 · イノシシ'),
 # 4 イノシシ
 CH('04', 'イノシシ', '検証4', BG_BOAR),
 P('boar_trap', fb=CARD('実際に使われた穴が、', '今も残っている。'), text=T('この説の強み', '使われた穴が残っている')),
 MAP(JPC, places=[{'at': P_AICHI, 'label': '愛知県 東栄町', 'side': 1, 'col': 'gold'}], note='佐藤宏之さんの論文に紹介'),
 PITS([TANE_PIT, {'label': '愛知県 東栄町', 'sub': '直径1m · 深さ2m · 枯れ草をかぶせる', 'w': 1, 'd': 2, 'hi': True}], ppm=180, gy=330, gap=640, m_ticks=2),
 MAP(JPC, places=[{'at': P_AICHI, 'label': '愛知県 東栄町', 'side': 1}, {'at': P_MISHIMA, 'label': '静岡県 三島市', 'side': 1, 'col': 'gold'}], note='イノシシよけの土手に沿った穴'),
 PITS([TANE_PIT, {'label': '愛知県 東栄町', 'sub': '深さ2m', 'w': 1, 'd': 2}, {'label': '静岡県 三島市', 'sub': '直径3m · 深さ2m50cm〜3m', 'w': 3, 'd': 3, 'hi': True}], ppm=150, gy=330, gap=560, m_ticks=3),
 MAP(JP, places=[{'at': P_KOCHI, 'label': '高知県の山あい', 'side': 1, 'col': 'gold'}], note='穴のそばにイモを埋めて誘った'),
 CLIP('clip_boar', fb=P('boar_live', fb=CARD('丸くて深い穴は、', 'イノシシに使われてきた。')), text=T('時代をこえて', 'イノシシの穴')),
 ROWS('鈴木忠司さん（考古学者）の推定', [('旧石器時代の穴の主な相手', 'イノシシ', True)]),
 rules(3),
 PITS([dict(TANE_PIT, hi=True), {'label': '愛知県 東栄町', 'sub': '直径1m', 'w': 1, 'd': 2}], ppm=180, gy=330, gap=640, m_ticks=2, kicker='物差し1 · 形と大きさ'),
 GRID(DONE2, new=['3,0'], hi=3, total=False, kicker='深さは愛知の穴の半分'),
 ROWS('佐藤宏之さんの論文', [('物差し2', '並びと場所')]),
 CARD('イノシシだけを狙うなら、', '長い列は理にかなわない。', kicker='佐藤宏之さん'),
 {'layout': 'valley', 'kicker': '泥浴び場やけもの道のまわりに（模式図）', 'show': ['pits'], 'trail': 'けもの道', 'trail_at': .2, 'bg': None},
 {'layout': 'valley', 'kicker': '種子島 · 谷を囲む斜面に数基ずつ（模式図）', 'show': ['pits'], 'pits_at': 0, 'trail': 'けもの道', 'trail_at': 0, 'hi': 'pits', 'bg': None},
 rules(3, 2),
 CLIP('clip_boar', fb=P('boar_live', fb=CARD('イノシシは本来、', '森にすむ獣。')), start=3, text=T('佐藤宏之さん', 'イノシシは森にすむ獣')),
 CLIP('clip_forest', fb=P('forest', fb=CARD('シイやカシの', '茂る森。')), start=2, text=T('3万5000年前の立切遺跡', 'シイやカシの森')),
 P('acorns', fb=CARD('足もとには', 'どんぐり。'), text=T('物差し3 · まわりの自然', 'どんぐりが転がる森')),
 ASK(4),
 GRID(DONE2 + ['3,0'], new=['3,1', '3,2'], hi=3, total=False, kicker='3つの物差しのうち2つでいちばん高い'),
 GRID(DONE2 + ['3,0', '3,1', '3,2'], hi=3, total_at=.2, kicker='ここまで · イノシシ11点 · 蓄えの穴と同点'),
 GRID(DONE2 + ['3,0', '3,1', '3,2'], hi=3, col=3, kicker='勝負は最後の物差しへ'),
 COMMENT('あなたにお願い', 'コメントを読んで、次のテーマを決めています'),
 COMMENT('AIで確かめてほしい謎は？', '落とし穴のことでも、ほかの歴史の謎でも'),
 COMMENT('落とし穴のことでも', 'ほかの歴史の謎でも'),
 COMMENT('ぜひコメントで', '教えてください'),
 CARD('歴史の謎を、', 'AIと1つずつ確かめる。'),
 CARD('次の検証を見逃さないよう、', 'チャンネル登録を。'),
 # 5 結論
 CH('05', 'AIがたどり着いた答え', '全国402基を1枚の表に', None),
 CARD('AIは、', '視点を変えた。'),
 MAP(JP, places=[TANE_PL] + [dict(p, t=.3 + i * .15) for i, p in enumerate(PREF)], note='全国402基を1枚の表に'),
 BARS('全国402基のうち', [{'label': '静岡県', 'value': 255, 'text': '255基 · およそ63%', 'hi': True}, {'label': 'ほかの都道府県', 'value': 147, 'text': '147基'}], max=402),
 BARS('全国402基のうち', [{'label': '上位4県', 'value': 390, 'text': '390基', 'hi': True}, {'label': 'そのほか', 'value': 12, 'text': '12基'}], max=402, note='静岡・宮崎・鹿児島・神奈川'),
 BARS('全国402基のうち', [{'label': '上位4県', 'value': 390, 'text': '97%', 'hi': True}, {'label': 'そのほか', 'value': 12, 'text': '3%'}], max=402),
 TL('静岡の古い穴（佐藤宏之さんの論文）', [-40000, -10000], 5000, [{'y': -30000, 'label': '決まった地層の時期に集中', 'side': 1, 'hi': True}]),
 TL('静岡の古い穴（佐藤宏之さんの論文）', [-40000, -10000], 5000, [{'y': -30000, 'label': '決まった地層の時期に集中', 'side': 1}], spans=[{'from': -28000, 'to': -18000, 'label': 'およそ1万年 ほとんど作られない', 'hi': True}]),
 P('hakone_z13', [35.15, 138.98], (26000, 22000), text=T('静岡の穴の土の分析', '草原のように開けた景色')),
 CARD('森にすむイノシシとは', '合わない。'),
 ROWS('佐藤宏之さんの考え（静岡の穴）', [('第一の相手', 'イノシシ'), ('同じくらい', 'ほかの獣も', True)]),
 CARD('種子島の穴は、', 'その正反対。', bg=BG_SAKAI),
 ROWS('静岡と種子島', [('静岡', '草原 · 長い列 · 大きい'), ('種子島', '森 · 数基ずつ · 浅くて小さい', True)]),
 CARD('世界最古の穴と、日本でいちばん多い穴は、', '同じ仕掛けではなかった。', fs=64),
 GRID(DONE2 + ['3,0', '3,1', '3,2'], hi=3, col=3, kicker='最後の物差し · 道具と暮らしの跡'),
 CARD('槍先のような道具が、', 'ほとんど出ていない。', kicker='思い出してください', bg=BG_TOOLS),
 ROWS('出てくる道具（文化庁の説明）', [('たたく石', ''), ('すりつぶす石', '', True)]),
 P('acorns', fb=CARD('森の木の実を', '加工して食べる暮らし。'), text=T('文化庁の説明', '木の実を加工して食べる')),
 CARD('木の実を拾う人々の手もとに、', '獣を追い回す槍はない。', fs=66),
 SEC(show=3, pits=True, pit_at=.2, kicker='掘っておけば、相手から落ちる'),
 ROWS('佐藤宏之さん', [('深い穴', '獲物を生きたまま手に入れる', True)]),
 ROWS('佐藤宏之さん', [('深い穴', '獲物を生きたまま手に入れる'), ('見回り', '間をあけて確かめれば済む', True)]),
 {'layout': 'valley', 'kicker': '木の実の森 · 獣の通り道 · 穴（模式図）', 'show': ['pits'], 'forest': True, 'trail': '獣の通り道', 'trail_at': .4, 'bg': None},
 CARD('槍を持たない人々に、', 'これほど都合のよい仕掛けはない。', fs=66),
 GRID(DONE2 + ['3,0', '3,1', '3,2'], new=['3,3'], hi=3, total=False),
 CARD('AIの判定は、', 'こうでした。', kicker='最終結果'),
 GRID(SC.keys(), hi=3, total_at=.2, kicker='最終結果 · イノシシ15点'),
 GRID(SC.keys(), hi=3, rank={0: 2, 1: 4, 2: 3, 3: 1}, kicker='最終結果'),
 CARD('AIが本当に驚いたのは、', '年代のほう。'),
 SEC(show=5, pits=True, pit_at=0, lid=True, kicker='佐野勝宏さん（東北大学）たちの計算'),
 SEC(show=5, pits=True, pit_at=0, lid=True, hi=[1, 3], kicker='火山灰の上下関係 + 年代測定の値'),
 TL_600,
 dict(TL_600),
 {'layout': 'valley', 'kicker': '600年ほどの幅の中で（模式図）', 'show': ['pits', 'fires'], 'bg': None},
 CARD('住み続けたかどうかまでは', '分からない。'),
 CARD('通りすがりに1度だけ掘った', '穴ではなかった。', fs=70),
 ROWS('佐藤宏之さん', [('落とし穴', '一定の場所を長く使う、腰をすえたやりかた', True)]),
 ROWS('暮らしの姿', [('教科書', '獣を追って移り住む'), ('落とし穴', '同じ場所に戻ってくる', True)]),
 CARD('穴が待っていたのは、', 'イノシシだけではない。'),
 CARD('同じ谷に戻ってくる', '人間そのもの。', gold=1, bg=BG_SAKAI),
 CARD('この結論の', '弱いところは4つ。', kicker='ただし'),
 weak(1, 0),
 ROWS('穴の中から', [('イノシシの骨', '確認できず'), ('ほかの獣の骨', '確認できず', True)]),
 CARD('15点は、', '状況証拠の点数。', kicker='弱点 1'),
 weak(2, 1),
 PITS([dict(TANE_PIT, hi=True), {'label': '後の時代のイノシシ用', 'sub': '深さ2mほど', 'w': 1, 'd': 2}], ppm=180, gy=330, gap=640, m_ticks=2, kicker='弱点 2 · 深さ'),
 CARD('イノシシは本当に', '出られなかったのか。', kicker='確かめられていない'),
 weak(3, 2),
 ROWS('呼びかたの違い', [('鹿児島県の資料', '世界最古'), ('文化庁', '日本列島でも最古級', True)]),
 CARD('海外で見つかっていないのは、', 'まだ探されていないだけかも。', fs=64),
 CARD('402基は、', '2022年3月末の時点。', kicker='弱点 3'),
 weak(4, 3),
 CARD('物差しを変えれば、', '順位が動く余地がある。', kicker='弱点 4'),
 GRID(SC.keys(), hi=0, kicker='蓄えの穴も11点 · 消えたわけではない'),
 CARD('3万5000年前の穴を', 'ここまで語れる理由。', bg=BG_SAKAI),
 SEC(show=5, pits=True, pit_at=0, lid=True, kicker='火山灰を1枚ずつ見分け、1基ごとに記録した人々'),
 CARD('今ある記録から', '考える限り。', kicker='条件つきの答え'),
 AI('AIの判定は、', 'こうでした。'),
 AI('いちばん筋が通る相手は、', 'イノシシ。', gold=1),
 AI('穴は、旧石器人が', '同じ谷に戻り続けたしるし。'),
 CLIP('clip_forest', fb=P('forest', fb=CARD('シイの森に、', '朝の光。')), start=4, text=T('およそ3万5000年前の種子島', 'シイの森に朝の光')),
 P('acorns', fb=CARD('斜面の穴を', '1つずつのぞく。'), text=T('木の実を抱えて', '斜面の穴を1つずつ')),
 SEC(show=3, pits=True, pit_at=0, lid=False, kicker='枯れ草のふたが落ちていないか'),
 CLIP('clip_fire', fb=P('sakai_z16', SAKAI, (2000, 1700)), text=T('谷の向こう', 'たき火の煙')),
 COMMENT('獲物を穴へ追い込んだ？', 'それとも'),
 COMMENT('通り道に掘って待った？', 'あなたはどう思いますか'),
 COMMENT('ぜひコメント欄へ', 'あなたの考えを教えてください'),
 P('sakai_z14', SAKAI, (10000, 9000)),
]

lines = json.load(open('lines.json', encoding='utf-8'))
assert len(S) == len(lines), (len(S), len(lines))
ASR = {}

def credit(imgs):
    g = [i for i in imgs if i in GSI_KEYS]; ph = [PHOTO[i] for i in imgs if i in PHOTO]
    return '・'.join((['出典：国土地理院（空中写真）'] if g else []) + ph)
def fit(k, sp):   # a photograph's span (source px across) must not exceed what it has, or the frame shows black bars
    if k not in A or A[k]['z'] is not None: return sp
    return min(sp, int(A[k]['w'] * .98), int(A[k]['h'] * 16 / 9 * .98))
def resolve(s):   # a photo or clip that was not downloaded falls back to its fb (another picture of the same thing, or the words on a card)
    while s.get('layout') in ('photo', 'clip') and ((s['layout'] == 'photo' and s['img'] not in A) or (s['layout'] == 'clip' and 'clip:' + s['clip'] not in A)):
        fb = s.get('fb') or CARD(*[v for v in [s.get('text', {}).get('title')] if v] or ['']); fb = dict(fb)
        if s.get('text') and fb['layout'] in ('photo', 'clip') and not fb.get('text'): fb['text'] = s['text']
        s = fb
    if s.get('layout') == 'photo' and s.get('at') is None: s['at'] = ctr(s['img'])
    s.pop('fb', None)
    if s.get('bg') and s['bg']['img'] not in A: s['bg'] = None
    elif s.get('bg') and s['bg'].get('at') is None: s['bg'] = dict(s['bg'], at=ctr(s['bg']['img']))
    return s
for i, (s, l) in enumerate(zip(S, lines)):
    s = S[i] = resolve(dict(s))
    for k in [k for k, v in s.items() if v is None]: s.pop(k)
    if s.get('layout') == 'photo': s['span'] = [fit(s['img'], v) for v in s['span']]
    if s.get('bg'): s['bg'] = dict(s['bg'], span=fit(s['bg']['img'], s['bg']['span']))
    imgs = [i for i in [s.get('img')] + ([s['bg']['img']] if s.get('bg') else []) if i]
    if s.get('layout') == 'clip': s['source'] = A['clip:' + s['clip']]['credit']
    if imgs:
        c = credit(imgs); keep = s.get('source', '')
        s['source'] = (keep + '・' + c) if keep and not keep.startswith('出典：国土地理院') else c
    t = say(l['id'], l['text'])
    if t != l['text']: s['say'] = t
    if l['id'] in ASR: s['asr'] = ASR[l['id']]
# Same picture, next sentence: continue the shot (cont) instead of cutting to an identical frame
ALWAYS = {'timeline', 'bars', 'grid', 'section', 'valley'}
def same_picture(a, b):
    if a['layout'] != b['layout']: return False
    if a['layout'] == 'photo': return a['img'] == b['img']
    if a['layout'] == 'clip': return a['clip'] == b['clip'] and not b.get('start')
    if a['layout'] == 'map': return a['view'] == b['view']
    if a['layout'] in ALWAYS: return a.get('axis') == b.get('axis') and a.get('mode') == b.get('mode') and a.get('kicker', '')[:6] == b.get('kicker', '')[:6]
    if a['layout'] in ('rows', 'calc', 'theories'): return a.get('kicker') == b.get('kicker')
    return False
for a, b in zip(S, S[1:]):
    if same_picture(a, b):
        b['cont'] = True
        if 'bg' in a: b['bg'] = a['bg']
        elif 'bg' in b: b.pop('bg')
        if a.get('source') and not b.get('source'): b['source'] = a['source']
names = sorted({n for v in PHOTO.values() for n in re.sub(r'（.*', '', v.replace('写真：', '').replace('映像：', '')).split('、') if n})
out = {'_about': 'One entry per sentence (same order as script.txt); generated by tools/make_scenes.py (Claude Code). Layouts: index.html L.*.',
       'title': '世界最古の落とし穴', 'title_en': 'The Oldest Pitfall Traps', 'mysteries': ['蓄えの穴', '大きな獣', 'シカ', 'イノシシ'], 'chapter_label': 'CHECK',
       'credits': ['空中写真　出典：国土地理院（地理院タイル）　地図　Natural Earth（パブリックドメイン）をもとに作図',
                   '資料　文化庁・鹿児島県・静岡県・三島市郷土資料館・上野原縄文の森の解説、佐藤宏之（2002）、春成秀爾（2001）、佐野勝宏ほか',
                   *(['写真・映像　' + '、'.join(names) + '（Wikimedia Commons、パブリックドメイン・CC0）'] if names else []),
                   '音声　VOICEVOX:青山龍星',
                   '地層・穴・遺跡の図は、資料と台本の数字をもとにした模式図です。点数はAIと制作者がつけた目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
