#!/usr/bin/env python3
"""Scene assignment for 除夜の鐘 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (joya is this film's addition: the bell's parts, the three parts of one strike, beats, the mouth swaying oval,
the two striking seats, the casting mould, old vs Edo bell, the requisitioned bells — all schematics without figures).
Owner's rule (README 映像の割合): full-screen moving footage ≥ 40 % of the runtime and never more than 20 s without moving film —
so most sentences are film (CL), and consecutive sentences keep the same clip running.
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
def COMMENT(text, sub=None, bg={'clip': 'clip_snow_vallescaldera_forest_snowfall', 'a': .3}): return {'layout': 'comment', 'text': text, 'sub': sub, 'bg': bg}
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


def JY(mode, kicker=None, **kw): return {'layout': 'joya', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def pt(*show, **kw): return JY('parts', '梵鐘のつくり（模式図）', show=list(show), **kw)
def en(hi=None, **kw): return JY('env', '1回ついた鐘の音（模式図）', hi=hi, **kw)
def bt(show='sum', **kw): return JY('beat', 'うなりの仕組み（模式図）', show=show, **kw)
def ov(**kw): return JY('oval', '鐘の口を下から見る（模式図・揺れは大げさに）', **kw)
def tp(**kw): return JY('top', '鐘を上から見る（模式図）', **kw)
def mo(stage='empty', **kw): return JY('mold', '鐘の型（断面の模式図）', stage=stage, **kw)
def ev(hi=None, **kw): return JY('evol', '古い鐘と今の鐘（模式図）', hi=hi, **kw)
def rq(p=1, **kw): return JY('req', '戦争中の金属供出（模式図）', p=p, **kw)
TH4 = [{'k': '説 1', 'name': '手仕事の\n偶然'}, {'k': '説 2', 'name': '蓮の花の\n重み'}, {'k': '説 3', 'name': '形が\n育った'}, {'k': '説 4', 'name': '聞く人の\n耳'}]
THBG = {'clip': 'clip_newyear_shrine1957_night_crowd', 'a': .3}
def th4(kicker='何が鐘をうならせたのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, bg=kw.pop('bg', THBG), **kw)
N4 = ['手仕事の偶然', '蓮の花の重み', '形が育った', '聞く人の耳']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
def TLX(axis, step, events, fmt='year', note=None, kicker='鐘の歩み'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
def e(y, label, sub, side, hi=False): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi}
TA = [e(575, '中国・陳の鐘', '日本の鐘の祖先の形', -1), e(698, '妙心寺の鐘', '年がわかる日本最古の鐘', 1), e(710, '平城京', '奈良に都が置かれる', -1)]
def tla(*hi, note=None): return TLX([540, 760], 20, [dict(x, hi=True) if x['y'] in hi else x for x in TA], note=note)
TB = [e(1100, '宋の禅寺', '大みそかに鐘をつく習わし', -1), e(1250, '鎌倉時代', '日本に伝わる', 1), e(1450, '室町時代', '大みそかの行事に', -1), e(1927, 'ラジオ中継', '寛永寺の鐘が電波に', 1)]
def tlb(*hi, note=None): return TLX([1000, 2000], 100, [dict(x, hi=True) if x['y'] in hi else x for x in TB], note=note, kicker='除夜の鐘の歩み（諸説あり）')
TK = [e(698, '妙心寺の鐘', '鋳造', -1), e(1330, '徒然草', '兼好が鐘の音を記す', 1), e(2026, '今', '', -1)]
def tlk(note=None): return TLX([600, 2100], 100, [dict(x, hi=True) for x in TK], note=note)
TE = [e(1708, '大きく作り直す', 'だが響きが良くない', -1), e(1743, 'もう一度作り直す', '人々の寄付で', 1)]
def tle(*hi, note=None): return TLX([1700, 1750], 10, [dict(x, hi=True) if x['y'] in hi else x for x in TE], note=note, kicker='永観堂の鐘')
JPV = {'c': [35.6, 136.6], 'w': 12}
EASIA = {'c': [33.5, 126.0], 'w': 24}
KYOTO = [35.022, 135.721]; DAZAIFU = [33.521, 130.535]; TAKAOKA = [36.754, 137.026]; KAMAISHI = [39.276, 141.886]; UENO = [35.715, 139.775]
OTSU = [35.013, 135.853]; HIROSHIMA = [34.395, 132.454]; NARA = [34.685, 135.805]; JIANKANG = [32.06, 118.79]

S = [
 # はじめに (1-22)
 CL('bell_open', text=T('つき終えたあとも', 'なぜうなり続けるのか')),
 CL('bell_night'),
 CL('bell_night'),
 en(2, full=True),
 CL('winter_night'),
 CL('temple_roofs'),
 pt(strike=True),
 pt(strike=True),
 CL('bell_closeup'),
 CL('church_bell', text=T('西洋の教会の鐘', '内側の舌が当たって鳴る')),
 CL('church_bell'),
 CL('bell_tower', text=T(None, '日本の寺の鐘は動かない')),
 CL('bell_strike2'),
 CL('bell_strike2'),
 PH('old_bell_print', text=T('録音機も計測器も', 'ない時代から')),
 PH('caster_old', text=T('昔の鋳物師たちは', '音の波をどう残したのか')),
 CL('foundry_pour', text=T(None, '狙って作ったのか')),
 CL('foundry_pour'),
 CL('bell_night2', text=T('今回は', '除夜の鐘のうなりの謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 3つに分かれる音 (23-57)
 CH('01', '3つに分かれる音', '梵鐘とは何か'),
 CL('bell_tower2'),
 CL('bell_closeup2', text=T('寺でつく大きな鐘', '梵鐘')),
 CL('molten', text=T('銅に錫を混ぜた', '青銅')),
 CL('molten', text=T('高岡の梵鐘', '錫はおよそ12〜15％')),
 CL('foundry_finish'),
 CL('foundry_finish'),
 CL('foundry_finish'),
 CL('foundry_hoist', text=T('大きな鐘は', '1トンを軽く超える')),
 pt(),
 pt('kuchi'),
 CL('town_view'),
 pt('za'),
 PH('lotus', text=T('蓮の花をかたどった飾り', 'つきざ')),
 pt('za', 'shumoku', strike=True),
 CL('bell_strike'),
 CL('bell_strike'),
 en(),
 en(0),
 en(1),
 en(1),
 CL('town_night'),
 en(2),
 en(2),
 en(2, mark='40〜50秒'),
 CL('bell_night'),
 CL('bell_tower3'),
 CL('bell_tower3'),
 CL('bell_night'),
 bt(2),
 bt('sum'),
 bt('sum'),
 CL('bell_closeup'),
 CL('bell_closeup'),
 CL('temple_old'),
 # 02 698年の鐘 (58-92)
 CH('02', '698年の鐘', '日本の鐘の始まり'),
 PH('myoshinji', text=T('京都・妙心寺', '国宝の鐘')),
 CL('bell_closeup2', text=T('高さ およそ1.5メートル', '口の直径 86センチ')),
 PH('myoshinji2', text=T('内側に', '浮き出した文字')),
 tla(698),
 tla(698, 710),
 CL('kyoto_temple', text=T('作られた年がわかる鐘として', '日本最古とされる')),
 MP(JPV, '鐘に刻まれた地名', pins=[PL(DAZAIFU, '福岡県', -1, hi=1), PL(KYOTO, '京都', 1)]),
 MP(JPV, '九州から京都へ', pins=[PL(DAZAIFU, '福岡県', -1, hi=1), PL(KYOTO, '京都・妙心寺', 1, hi=1)], routes=[RT([DAZAIFU, [34.0, 132.5], KYOTO])]),
 PH('kanzeonji', text=T('太宰府・観世音寺', 'よく似た古い鐘')),
 PH('kanzeonji', text=T('2つは', '兄弟のような鐘？')),
 CL('sea_voyage', text=T(None, '日本の鐘はどこから来たのか')),
 PH('chen_bell', text=T('奈良国立博物館', '小さな青銅の鐘')),
 PH('chen_bell', text=T('高さは', '40センチに満たない')),
 MP(EASIA, '575年　中国・陳の国', pins=[PL(JIANKANG, '陳の都（今の南京）', -1, hi=1), PL(NARA, '奈良', 1)]),
 pt('ryu', 'za'),
 CL('nara_temple', text=T(None, '日本の鐘の祖先にあたる形')),
 CL('monks', text=T('鐘は', '仏教とともに大陸から')),
 CL('bell_tower'),
 pt('chi'),
 PH('chen_bell', text=T('575年の小さな鐘には', 'この突起がない')),
 CL('kyoto_temple2'),
 ev(),
 ev(0, sound=True),
 ev(0),
 CL('bell_night3'),
 CL('bell_night3'),
 CL('newyear_temple', text=T(None, '除夜の鐘という風習')),
 CL('monks2', text=T('元は', '中国・宋の禅寺の習わし')),
 tlb(1250, 1450),
 CL('radio'),
 CL('radio', text=T('1927年', '寛永寺の鐘が初めて電波に')),
 CL('newyear_crowd'),
 CL('foundry_pour2'),
 CL('foundry_pour2'),
 # 03 やり直しのきかない音 (93-130)
 CH('03', 'やり直しのきかない音', '鐘作り'),
 CL('clay_hands', text=T(None, '鐘作りは、土から始まる')),
 CL('foundry_mold'),
 mo('empty', tags=True),
 mo('empty', gap='隙間＝鐘の厚み'),
 mo('empty', gap='広い → 厚い鐘', gsub='狭い → 薄い鐘'),
 CL('foundry_mold'),
 CL('furnace'),
 CL('molten2', text=T('温度はおよそ', '1200度')),
 mo('pour'),
 CL('foundry_pour'),
 CL('foundry_pour'),
 CL('foundry_pour3'),
 CL('sparks'),
 CL('clay_hands2'),
 CL('clay_hands2'),
 mo('cool'),
 mo('out'),
 CL('foundry_finish2'),
 CL('bell_strike3'),
 CL('foundry_dark'),
 CL('foundry_dark', text=T('鋳上がったあとに', '音は整えられない')),
 CL('woodwork'),
 CL('strings'),
 CL('bell_strike3'),
 CL('bell_tower'),
 CL('factory_line'),
 CL('foundry_hands'),
 CL('foundry_finish'),
 CARD('鐘の形と厚みのつり合い', '銅と錫の割合', '流し込むときの温度'),
 CL('bell_tower2'),
 CARD('厚ければ　高い音', '薄ければ　低い音'),
 CL('foundry_break'),
 CL('foundry_work', text=T('1つの鐘に', 'およそ200の工程')),
 CL('bell_strike'),
 PH('caster_old2', text=T('録音もなく', '図面も乏しかった時代')),
 CL('bell_night'),
 CL('foundry_hands'),
 # 04 丸くない鐘 (131-176)
 CH('04', '丸くない鐘', '科学の目'),
 CL('lab', text=T(None, '鐘の音を科学の目で')),
 ov(),
 ov(),
 CL('oscilloscope', text=T('1秒間に', '100回以上')),
 CL('vibration'),
 ov(two=True, same=True, l1='どの向きに揺れても', l2='同じ高さの音'),
 CL('foundry_hands2'),
 ov(two=True, thick=True, l1='少し厚い所がある', l2='向きが変わると'),
 ov(two=True, l1='わずかに低い音', l2='わずかに高い音'),
 CL('oscilloscope2'),
 bt('sum'),
 PH('miidera', text=T('滋賀・三井寺の鐘', 'およそ1秒間隔のうなり')),
 PH('miidera2', text=T('江戸時代の初めに作られた', '音の良さで知られる鐘')),
 CL('oscilloscope'),
 CL('temple_grounds'),
 CL('temple_grounds'),
 CL('mountain_view'),
 CL('town_view2'),
 CL('lab'),
 PH('caster_old3', text=T('昔の職人は', 'それを狙っていたのか')),
 th4(),
 th4(hi=0),
 CL('clay_hands'),
 CL('clay_hands'),
 ov(two=True, thick=True, l1='ゆがみ', l2='2つの音'),
 CL('bell_strike2'),
 CL('foundry_finish2', text=T('高岡の作り手', '真円に仕上げるとうならない')),
 CL('factory_machine'),
 CL('foundry_hands2'),
 CL('foundry_hands2'),
 CL('bell_closeup2'),
 rq(0),
 CL('bell_strike'),
 CL('foundry_summer', text=T(None, '夏の終わりの鋳物場')),
 CL('clay_hands3'),
 CL('clay_hands3'),
 CL('clay_hands3'),
 CL('bell_tower3'),
 CL('bell_strike3'),
 CL('furnace2'),
 WK(1, 'だが、この説にも', '弱点がある'),
 bt('sum'),
 bt('sum'),
 CL('bell_night2'),
 CL('bell_night2'),
 # 05 蓮の花の重み (177-200)
 CH('05', '蓮の花の重み', '第2の説'),
 th4(hi=1),
 pt('za', 'shumoku', strike=True),
 PH('tsukiza', text=T('つきざは', '少し盛り上がっている')),
 CL('bell_closeup', text=T('その分だけ', '青銅が厚い')),
 tp(),
 tp(hi=True),
 CL('computer', text=T('鐘の形を', 'コンピューターの中に再現')),
 tp(hi=True, l1='つきざの向き：重りとして働く', l2='もう一方：働かない'),
 bt('sum'),
 PH('lotus', text=T('蓮の花は', '音の波を刻む重り')),
 CL('bell_closeup'),
 CL('temple_gate', text=T(None, '寺の門前')),
 CL('bell_hoist'),
 CL('bell_strike2'),
 PH('tsukiza2', text=T('つきざの', '花びらに指を当てる')),
 PH('tsukiza2'),
 WK(2, 'だが、この説にも', '弱点がある'),
 CL('computer'),
 PH('old_book', text=T('職人が知っていた記録は', '見つかっていない')),
 PH('chen_bell', text=T('蓮の花の飾りは', '中国の古い鐘にも')),
 CL('temple_old'),
 CL('temple_old'),
 CL('temple_old'),
 # 06 下がっていく花 (201-222)
 CH('06', '下がっていく花', '第3の説'),
 th4(hi=2),
 ev(),
 ev(0),
 ev(1, arrow=True),
 CL('bell_strike3'),
 CL('bell_strike3'),
 CL('bell_closeup2'),
 ev(1, rim=True),
 ev(1, rim=True, arrow=True),
 PH('edo_bell_print', text=T('今の除夜の鐘の響きは', '江戸時代くらいに定まった？')),
 CL('bell_tower'),
 CL('bell_tower'),
 CL('foundry_mold2'),
 CL('foundry_mold2'),
 CL('foundry_hands'),
 WK(3, 'だが、この説にも', '弱点がある'),
 CL('foundry_finish'),
 CL('radio2'),
 PH('edo_bell_print2'),
 CL('bell_strike'),
 CL('bell_strike'),
 # 07 聞く人の耳 (223-255)
 CH('07', '聞く人の耳', '第4の説'),
 th4(hi=3),
 CL('townspeople'),
 PH('tsurezure', text=T('兼好法師', '徒然草')),
 PH('tsurezure2', text=T('鐘の声は', '黄鐘調（おうしきちょう）')),
 CL('foundry_pour3'),
 CL('travel_road'),
 PH('myoshinji', text=T('兼好が挙げた鐘の1つ', '今の妙心寺の鐘')),
 tlk(),
 PH('kenko', text=T('兼好にとっても', '遠い昔からの声')),
 CL('townspeople2'),
 PH('eikando', text=T('京都・永観堂', '鐘の歩み')),
 tle(1708),
 CL('bell_strike2'),
 PH('inscription', text=T('鐘に残された文', '「音が滞っている」')),
 tle(1708, 1743),
 CL('bell_closeup'),
 CL('bell_closeup'),
 CL('molten', text=T('1トンを超える青銅を', '溶かし直した')),
 CL('temple_grounds2'),
 CL('crowd_temple'),
 CL('bell_strike3'),
 CL('bell_night'),
 CL('crowd_temple2'),
 CARD('35年待った音だった。'),
 WK(4, 'だが、この説にも', '弱点がある'),
 PH('tsurezure', text=T('徒然草が語るのは', '音の高さ')),
 PH('tsurezure', text=T(None, 'うなりには触れていない')),
 CL('oscilloscope'),
 CL('foundry_pour'),
 CL('kyoto_street'),
 CL('newyear_temple'),
 CL('newyear_temple'),
 # 08 決着はついていない (256-270)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 CL('bell_tower2', text=T('もしかすると', '1つにつながっている')),
 CL('clay_hands'),
 CL('townspeople'),
 CL('foundry_mold'),
 CL('molten2'),
 CL('foundry_hands2'),
 PH('old_book', text=T('途中を書き残した記録は', '乏しい')),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、', '誠実に言えることの全てである。'),
 # 09 消えた鐘と戻った鐘 (271-323)
 CH('09', '消えた鐘と戻った鐘', '戦争と復興'),
 CL('bell_tower3'),
 CL('scrap_drive', text=T('戦争中', '寺の鐘が次々に差し出された')),
 CL('scrap_melt'),
 rq(),
 CL('drum'),
 CL('postwar_city'),
 MP(JPV, '富山県', pins=[PL(TAKAOKA, '高岡', 1, hi=1), PL(KYOTO, '京都', -1)]),
 CL('foundry_work', text=T('高岡', '400年以上続く鋳物の町')),
 CL('foundry_pour2', text=T('1つの工房で', '年に200もの鐘')),
 CL('hiroshima'),
 MP({'c': [37.8, 139.5], 'w': 9}, '岩手県', pins=[PL(KAMAISHI, '釜石', -1, hi=1), PL(TAKAOKA, '高岡', -1)]),
 CL('bell_tower'),
 CL('foundry_mold'),
 CL('foundry_pour'),
 CL('foundry_hoist'),
 CL('foundry_dark'),
 CL('bell_old'),
 CL('bell_old'),
 CL('temple_day'),
 CL('town_view'),
 PH('myoshinji', text=T('698年の妙心寺の鐘', '長い務めを終えた')),
 PH('myoshinji2', text=T('昭和48年', '鐘つき堂から下ろされた')),
 CL('radio2'),
 CL('bell_tower2'),
 CL('bell_strike', text=T('1300年前の職人の仕事が', '今も耳に届く')),
 CL('newyear_street', text=T(None, '昔の大みそか')),
 CL('family_home'),
 CL('bell_night3'),
 CL('winter_night'),
 CL('family_home2'),
 CL('bell_strike2', text=T('鐘をつく数', '108回')),
 CL('bell_strike2'),
 CL('bell_strike2'),
 CL('newyear_temple2'),
 ov(two=True, thick=True, l1='かすかなゆがみ', l2='2つの音'),
 ov(two=True, same=True, l1='寸分の狂いもなければ', l2='波は生まれない'),
 CL('clay_hands3'),
 CL('bell_night'),
 CL('bell_night'),
 CL('winter_night2'),
 th4('あなたはどの説が真実に近いと思いますか'),
 th4('あなたはどの説が真実に近いと思いますか', hi=0),
 th4('あなたはどの説が真実に近いと思いますか', hi=1),
 th4('あなたはどの説が真実に近いと思いますか', hi=2),
 th4('あなたはどの説が真実に近いと思いますか', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', '子どものころに聞いた鐘の思い出、鐘をついたことのあるかた'),
 CL('bell_night2', text=T('今年の大みそか', 'つき終えたあとの波を')),
 en(2, full=True),
 CL('foundry_hands'),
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
CHK = {23: '01', 58: '02', 93: '03', 131: '04', 177: '05', 201: '06', 223: '07', 256: '08', 271: '09'}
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
ALWAYS = {'timeline', 'bars', 'joya'}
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
       'title': '除夜の鐘はなぜうなり続けるのか', 'title_en': 'The New Year Bell: Why Does It Keep Breathing?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　高岡・関東の鋳造所の説明、研究報告ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '鐘のつくり・音の移り変わり・うなり・鐘の揺れ・型などの図は、',
                   '台本の説明をもとにした模式図です。',
                   '揺れの大きさや色、形は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
