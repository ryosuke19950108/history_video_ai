#!/usr/bin/env python3
"""Scene assignment for 正倉院の畳 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (tatami is this film's addition: the mat's layers, the makomo core, the weave, the splice, the 御床, edge cloth by rank,
room plans, renewing a mat — schematics without figures).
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
def COMMENT(text, sub=None, bg={'clip': 'clip_room_japan1957_kimono_women_shoji', 'a': .3}): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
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


def TT(mode, kicker=None, **kw): return {'layout': 'tatami', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def pa(hi=None, **kw): return TT('parts', '畳のつくり（模式図）', hi=hi, **kw)
def co(stage=1, **kw): return TT('core', '正倉院の畳の芯（模式図）', stage=stage, **kw)
def wv(**kw): return TT('weave', '畳表の目（模式図）', **kw)
def sp(stage='short', **kw): return TT('splice', '中継ぎ（模式図）', stage=stage, **kw)
def bd(**kw): return TT('bed', '御床と畳（模式図・寸法は報告による）', **kw)
def hr(hi=None, **kw): return TT('heri', '畳縁と身分（模式図）', hi=hi, **kw)
def rm(hi=None, **kw): return TT('room', '部屋の広さ（模式図）', hi=hi, **kw)
def rn(hi=None, **kw): return TT('renew', '畳の直し方（模式図）', hi=hi, **kw)
TH4 = [{'k': '説 1', 'name': '草の\n使い分け'}, {'k': '説 2', 'name': '湿った国の\n床'}, {'k': '説 3', 'name': '身分の\nしるし'}, {'k': '説 4', 'name': '靴を脱ぐ\n暮らし'}]
THBG = {'clip': 'clip_tatami_japan1955_woman_low_table_shoji', 'a': .3}
def th4(kicker='なぜ畳は形を保ってきたのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, bg=kw.pop('bg', THBG), **kw)
N4 = ['草の使い分け', '湿った国の床', '身分のしるし', '靴を脱ぐ暮らし']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
def TLX(axis, step, events, fmt='year', note=None, kicker='正倉院の宝物'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
def e(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
TA = [e(724, '聖武天皇が即位', '', -1), e(752, '大仏の開眼', '東大寺', 1), e(756, '宝物を大仏に納める', '光明皇后', -1), e(770, '秦刀良に位', '畳作りの職人', 1)]
def tla(*hi, note=None): return TLX([715, 780], 5, [dict(x, hi=True) if x['y'] in hi else x for x in TA], note=note)
TB = [e(756, '天皇の寝台の敷物', '奈良時代', -1), e(1000, '貴族の座る場所', '平安時代', 1), e(1450, '座敷に敷き詰める', '室町時代', -1), e(1750, '町の人々の寝床', '江戸時代の中ごろ', 1)]
def tlb(*hi, note=None): return TLX([700, 1900], 100, [dict(x, hi=True) if x['y'] in hi else x for x in TB], note=note, kicker='畳を使った人々（目安）')
JPV = {'c': [34.6, 134.0], 'w': 9}
KINKI = {'c': [34.75, 135.7], 'w': 2.4}
KYUSHU = {'c': [32.9, 131.0], 'w': 5}
NARA = [34.689, 135.840]; BINGO = [34.49, 133.36]; YATSUSHIRO = [32.507, 130.60]; KUMAMOTO = [32.80, 130.71]; YAMASHIRO = [34.90, 135.78]; KAWACHI = [34.66, 135.60]; OKAYAMA = [34.66, 133.92]

S = [
 # はじめに (1-21)
 CL('tatami_open', text=T('1200年以上前の畳が', 'なぜ今の畳と似ているのか')),
 PH('shosoin', text=T('奈良', '正倉院')),
 PH('shosoin_bed', text=T('聖武天皇の寝台', '御床')),
 pa(core='makomo', age=.9, show=['omote', 'toko', 'heri'], subs={'omote': 'い草を織り込む', 'toko': '厚みのある芯', 'heri': '錦の布の跡'}),
 CL('tatami_old', text=T(None, '色は茶色に、あちこちが欠けている')),
 CL('tatami_room'),
 CL('tatami_room', text=T(None, 'これは畳である')),
 CL('nara_temple', text=T('奈良時代', '海の向こうから学ぶ')),
 CL('nara_temple'),
 CL('sea_voyage', text=T('畳は', '古代の中国から見つかっていない')),
 CL('reeds_wetland', text=T(None, '日本で育った敷物')),
 CL('museum', text=T('2026年', '正倉院事務所が調査結果を公表')),
 CL('museum'),
 CL('weaving_loom', text=T('江戸時代に生まれたとされた織り方', 'すでに使われていた')),
 CL('weaving_loom', text=T(None, '800年以上も早い')),
 CL('house_interior'),
 CL('house_interior'),
 CL('tatami_room2', text=T('今回は', '正倉院の畳 変わらない形の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 重ねるから畳 (22-55)
 CH('01', '重ねるから畳', '畳とは何か'),
 CL('tatami_maker'),
 pa(),
 pa('omote'),
 pa('toko'),
 pa('heri'),
 CL('tatami_room2'),
 CL('mat_weave', text=T('畳', 'たたむ・重ねる')),
 CL('mat_weave'),
 CL('mat_weave'),
 PH('kojiki', text=T('古事記', '菅の畳・皮の畳・絹の畳')),
 PH('ototachibana', text=T(None, '波の上に幾重もの畳')),
 PH('ototachibana'),
 CL('reeds_wetland', text=T('い草', '水辺を好む草')),
 PH('igusa_plant'),
 PH('igusa_plant', text=T(None, '中に白い綿のような組織')),
 PH('andon', text=T('い草の芯', '行灯の灯心')),
 CL('lamp_flame'),
 CL('lamp_flame'),
 CL('tatami_new', text=T('青々とした緑から', 'ゆっくり飴色へ')),
 CL('tatami_new'),
 CL('tatami_old'),
 CL('tatami_old'),
 CL('judo', text=T('海外の辞書にも', 'tatami')),
 CL('judo'),
 CL('futon_sleep'),
 CL('family_meal'),
 CL('reeds_wetland2'),
 CL('mat_weave2', text=T('敷物の2つの仲間', '織った筵 と 編んだ薦')),
 CL('mat_weave2'),
 CL('straw_rope', text=T('薦を編む技', '縄文時代の終わりごろ')),
 CL('rice_field', text=T('草を織る筵', '弥生時代の北部九州')),
 CL('straw_rope'),
 CL('nara_temple2'),
 # 02 光明皇后の贈り物 (56-85)
 CH('02', '光明皇后の贈り物', '奈良時代'),
 tla(756),
 CL('daibutsu', text=T('光明皇后', '夫の愛した品々を大仏に')),
 PH('mokuroku', text=T(None, '思い出して胸が砕けそうになる')),
 PH('mokuroku', text=T(None, '目録に残る言葉')),
 PH('shosoin', text=T(None, '正倉院の宝物の始まり')),
 CL('storehouse'),
 PH('shosoin_bed', text=T('木の寝台', '御床')),
 bd(mat=False),
 bd(mat=False),
 CL('daibutsu', text=T(None, '驚くほどつつましい姿')),
 bd(),
 bd(w2='畳の幅 およそ118センチ'),
 CL('tatami_maker2', text=T(None, '寝台の幅とほぼぴたりと合う')),
 bd(thick=True),
 CL('tatami_room', text=T('昔ながらの畳', '厚さ5〜6センチ')),
 CL('tatami_room'),
 CL('court_hall', text=T('当時の畳は', '部屋に敷き詰めない')),
 CL('court_hall'),
 PH('heian_court', text=T(None, '限られた身分の人々')),
 CL('reed_cut', text=T(None, '草の敷物は国の税にも')),
 PH('mokkan', text=T('木の札', '畳や薦の枚数')),
 PH('mokkan', text=T('埼玉県で見つかった', '8世紀初めの札')),
 CL('reed_cut'),
 PH('shoku_nihongi'),
 PH('shoku_nihongi', text=T('続日本紀', '備前の国から来た 秦刀良')),
 CL('tatami_maker2', text=T('狭い畳づくりが得意', '役所に40年余り')),
 tla(770),
 CL('tatami_maker3'),
 CL('tatami_maker3'),
 # 03 見えない所の手仕事 (86-150)
 CH('03', '見えない所の手仕事', '畳のつくり'),
 CL('tatami_maker4'),
 CL('tatami_maker4'),
 pa('toko', core='wara', flat=True),
 CL('straw', text=T(None, '今の畳の芯は藁')),
 pa('toko', core='makomo'),
 PH('makomo_plant', text=T('マコモ', '水辺の草')),
 CL('reeds_wetland3'),
 co(1),
 co(2),
 pa('omote', core='makomo'),
 CL('mat_weave3'),
 wv(),
 wv(n=20),
 CL('mat_weave3', text=T(None, 'きわめて高い密度')),
 CL('mat_weave3'),
 pa(core='makomo', show=['omote', 'toko', 'heri', 'ura'], subs={'heri': '錦'}),
 CL('sewing', text=T(None, '場所に応じて違う糸で縫い止める')),
 CL('sewing', text=T('紫色の革紐', '寝台にくくりつける')),
 CL('futon_sleep2'),
 CL('mat_weave4'),
 PH('engishiki', text=T('延喜式', '平安時代の決まり')),
 PH('engishiki', text=T('長さ9尺 幅5尺の敷物1枚', '10人分の仕事')),
 CL('weaving_loom2', text=T('5人が織り', '5人がい草を整える')),
 CL('weaving_loom2'),
 CL('sewing2'),
 CL('reed_cut2'),
 CL('weaving_loom3'),
 CL('futon_sleep2'),
 CL('tatami_maker5'),
 CL('museum2', text=T('2026年の調査', 'さらに細かな所まで')),
 CL('museum2'),
 CL('craftsman', text=T('い草の加工に携わる人', '伊勢神宮の品々を手がける技師')),
 CL('craftsman'),
 CL('microscope', text=T(None, '破片を顕微鏡でのぞく')),
 CL('microscope', text=T('表はい草', '芯はマコモ')),
 CL('microscope2'),
 CL('microscope2'),
 PH('kyosoku', text=T('聖武天皇の肘つき', 'エックス線で中を調べる')),
 CL('xray', text=T(None, 'マコモの芯とい草の筵')),
 CL('xray'),
 CL('futon_sleep'),
 CL('mat_weave5'),
 CL('mat_weave5', text=T('中継ぎ', 'い草をつなぎながら織る')),
 sp('short'),
 sp('short'),
 sp('join'),
 CL('weaving_loom4', text=T(None, 'つなぎ目は2か所')),
 sp('cut'),
 CL('mat_weave5'),
 sp('taper'),
 sp('taper'),
 CL('tatami_new'),
 MP(JPV, '広島県 備後地方', pins=[PL(BINGO, '備後', -1, hi=1), PL(NARA, '奈良', 1)]),
 CL('weaving_loom4'),
 CL('nara_temple3', text=T(None, 'はるか昔の都にも')),
 CL('nara_temple3'),
 CL('nara_temple3'),
 CL('craftsman2'),
 CL('blade', text=T(None, 'よく研いだ薄い刃で切りそろえる')),
 CL('blade'),
 CL('craftsman2'),
 CL('tatami_room3'),
 th4(),
 th4(),
 # 04 草の性質が決めた形 (151-177)
 CH('04', '草の性質が決めた形', '第1の説'),
 th4(hi=0),
 pa('omote', core='makomo', subs={'omote': '滑らかない草'}),
 pa('toko', core='makomo', subs={'toko': '弾力のある草'}),
 CL('sewing3'),
 CL('sewing3'),
 co(2, labels=[]),
 CL('tatami_maker'),
 CL('reeds_wetland4'),
 CL('lab', text=T('2026年 九州大学などの研究', 'い草の敷物と化学繊維の敷物')),
 CL('lab', text=T(None, '緊張や不安がやわらいだ')),
 CL('lab', text=T('参加者は17人', 'これだけでは言い切れない')),
 CL('tatami_room3'),
 CL('reed_cut3'),
 CL('reed_cut3'),
 CL('children'),
 CL('children'),
 CL('reed_cut3'),
 CL('children'),
 CL('tatami_maker2'),
 CL('tatami_maker2'),
 CL('tatami_maker2'),
 CL('tatami_maker2'),
 WK(1, 'だが、この説にも', '弱点がある'),
 pa('toko', core='wara', subs={'toko': '後の時代は藁'}),
 pa('toko', core='board', subs={'toko': '今は木の繊維の板・樹脂も'}),
 CL('factory'),
 # 05 湿った国の床 (178-204)
 CH('05', '湿った国の床', '第2の説'),
 th4(hi=1),
 CL('rain', text=T(None, '蒸し暑い夏、冷える冬')),
 CL('rain'),
 CL('storehouse2', text=T(None, '地面から離した高い床')),
 CL('storehouse2'),
 CL('house_interior2'),
 CL('house_interior2'),
 CL('mat_weave'),
 CL('reeds_wetland'),
 MP(KINKI, '延喜式に記された草の産地', pins=[PL(YAMASHIRO, '山城の国　い草の田', 1, hi=1), PL(KAWACHI, '河内の国　マコモの沼', -1, hi=1)]),
 CL('reed_cut'),
 PH('manyoshu', text=T('万葉集', '薦を編む手を恋心に重ねた歌')),
 PH('manyoshu'),
 CL('village'),
 CL('rain2'),
 CL('rain2'),
 CL('house_interior3'),
 CL('house_interior3'),
 CL('house_interior3'),
 CL('house_interior3'),
 WK(2, 'だが、この説にも', '弱点がある'),
 CL('asia_mats', text=T(None, '蒸し暑い土地は日本だけではない')),
 PH('asia_mats', text=T(None, 'アジアに広がる草の敷物')),
 PH('asia_mats2', text=T(None, '薄くて巻き取れる形')),
 CL('tatami_maker3', text=T(None, 'なぜ日本でだけ厚い畳に')),
 CL('rain'),
 # 06 身分を映す縁 (205-232)
 CH('06', '身分を映す縁', '第3の説'),
 th4(hi=2),
 CL('court_hall2', text=T('平安時代の貴族の屋敷', '畳が身分を示す')),
 hr(0),
 hr(),
 PH('karuta', text=T(None, 'かるたの絵札')),
 CL('court_hall2'),
 CL('court_hall2'),
 CL('procession'),
 PH('shosoin_bed', text=T(None, '仏教の戒律の書物に沿っていた？')),
 PH('shosoin_bed'),
 CL('castle'),
 CL('castle', text=T('江戸時代', '城の畳を取り仕切る武士')),
 CL('tea', text=T('茶の湯', '畳の目で道具の位置を決める')),
 CL('tea', text=T(None, '縁を踏まない')),
 CL('tea'),
 CL('court_hall3'),
 CL('court_hall3'),
 CL('court_hall3'),
 CL('court_hall3'),
 CL('court_hall3'),
 CL('court_hall3'),
 WK(3, 'だが、この説にも', '弱点がある'),
 CL('house_interior4'),
 CL('house_interior4', text=T('室町時代のころから', '部屋いっぱいに敷き詰める座敷')),
 CL('house_interior4'),
 CL('town_street'),
 CL('town_street', text=T(None, '町の長屋にまで')),
 # 07 靴を脱ぐ暮らし (233-264)
 CH('07', '靴を脱ぐ暮らし', '第4の説'),
 th4(hi=3),
 CL('shoes_off'),
 CL('shoes_off'),
 CL('family_meal'),
 CL('family_meal'),
 CL('futon_sleep'),
 rm(),
 rn(),
 rn(0),
 rn(2),
 CL('tatami_maker'),
 rm(6),
 PH('nagaya', text=T('江戸時代の中ごろ', '庶民の家に畳')),
 CL('village2', text=T('農村では', '明治になってから')),
 CL('village2'),
 CL('house_interior5'),
 CL('winter'),
 CL('house_interior5'),
 CL('house_interior5'),
 PH('tatamiya', text=T('江戸の長屋', '年の瀬')),
 PH('tatamiya'),
 CL('tatami_new'),
 CL('children2'),
 CL('children2'),
 CL('children2'),
 WK(4, 'だが、この説にも', '弱点がある'),
 CL('family_meal2'),
 CL('family_meal2'),
 CL('family_meal2'),
 CL('asia_mats'),
 CL('asia_mats'),
 # 08 決着はついていない (265-281)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 CL('tatami_room'),
 tlb(756),
 tlb(1000, 1450, 1750),
 CL('town_street2'),
 CL('town_street2'),
 pa(),
 pa('toko', core='makomo', subs={'toko': '奈良の畳の芯はマコモ'}),
 CL('nara_temple4'),
 CL('nara_temple4'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 揺れた産地 (282-330)
 CH('09', '揺れた産地', 'い草の今'),
 MP(KYUSHU, '熊本県 八代地方', pins=[PL(YATSUSHIRO, '八代', -1, hi=1), PL(KUMAMOTO, '熊本', 1)]),
 CL('cold_paddy', text=T('冬の冷たい田に植え', '夏の盛りに刈り取る')),
 CL('mud_dip', text=T(None, '泥を溶かした水にくぐらせる')),
 CL('mud_dip'),
 CL('tatami_new'),
 CL('farm'),
 BARS('熊本県のい草農家（農林水産省の統計）', [('2015年', 536, '536戸', False), ('2025年', 223, '223戸', True)]),
 BARS('熊本県のい草農家（農林水産省の統計）', [('2015年', 536, '536戸', False), ('2025年', 223, '223戸', True)]),
 CL('farm', text=T(None, '10年で半分以下')),
 CL('factory'),
 CL('rain3'),
 CL('flood', text=T('2025年夏', '豪雨')),
 CL('quake', text=T('2026年7月', '熊本で大きな地震')),
 CL('quake'),
 CL('weaving_loom'),
 CL('flood2'),
 CL('farm2'),
 CL('tatami_maker'),
 CL('carpentry', text=T('2020年 ユネスコ無形文化遺産', '木造建築を受け継ぐ職人の技')),
 CL('weaving_loom2', text=T('備後', '手織りの中継ぎ表')),
 CL('temple_building'),
 CL('nara_temple'),
 CL('craftsman'),
 CL('craftsman'),
 CL('tatami_room'),
 CL('tatami_room2'),
 CL('summer'),
 CL('children3'),
 CL('mat_beating', text=T(None, '大掃除の日')),
 CL('newspaper'),
 CL('mat_beating'),
 CL('mat_weave'),
 CL('daibutsu'),
 CL('tatami_room3'),
 CL('tatami_room3'),
 CL('futon_sleep'),
 CL('futon_sleep'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('畳の部屋の思い出もお待ちしています', 'い草の産地にゆかりのあるかたのお話も'),
 CL('tatami_room'),
 CL('mat_weave'),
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
CHK = {22: '01', 56: '02', 86: '03', 151: '04', 178: '05', 205: '06', 233: '07', 265: '08', 282: '09'}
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
ALWAYS = {'timeline', 'bars', 'tatami'}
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
       'title': '正倉院の畳はなぜ今の畳と似ているのか', 'title_en': 'The Shosoin Tatami: Why Has It Kept Its Form?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　宮内庁正倉院事務所の調査報告、延喜式、農林水産省の統計ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '畳のつくり・芯・目・中継ぎ・御床・畳縁・部屋などの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、寸法の一部は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
