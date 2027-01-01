#!/usr/bin/env python3
"""Scene assignment for 白川郷 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (gassho is this film's addition: roof pitch, cross-section, the roof frame, stitching the thatch,
the glass-rod rain test, orientation, snow, saltpetre, yui — schematics without figures).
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


def GS(mode, kicker=None, **kw): return {'layout': 'gassho', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def pit(**kw): return GS('pitch', '屋根の勾配（模式図）', **kw)
def sec(hi=None, **kw): return GS('section', '合掌造りの断面（模式図）', hi=hi, **kw)
def frm(stage, **kw): return GS('frame', '大屋根の組み方（模式図）', stage=stage, **kw)
def gl(layers, **kw): return GS('glass', 'ガラス棒の実験（模式図）', layers=layers, **kw)
def drp(**kw): return GS('drop', '水の道（模式図）', **kw)
def ens(stage, **kw): return GS('ensho', '塩硝づくり（模式図）', stage=stage, **kw)
TH4 = [{'k': '説 1', 'name': '雪を\n落とす'}, {'k': '説 2', 'name': '蚕を\n育てる'}, {'k': '説 3', 'name': '床下の\n塩硝'}, {'k': '説 4', 'name': '大きな\n家族'}]
def th4(kicker='なぜ急で大きな屋根なのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, bg=kw.pop('bg', None), **kw)
N4 = ['雪を落とす屋根', '蚕の眠る場所', '床の下の仕事', '大きな家族の家']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
def TLX(axis, step, events, fmt='year', note=None, kicker='合掌造りの年月'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
def e(y, label, sub, side, hi=False, dy=0): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi, 'dy': dy}
TA = [e(1690, '最も古い家（推定）', '1600年代の終わり', -1), e(1750, '家が大きくなっていく', '〜1800年代の中ごろ', 1), e(1792, '葺き替えの帳面', '結の記録', -1), e(1870, '養蚕が主な産業に', '1800年代の後半', 1), e(1930, '「合掌造り」の呼び名', '1930年前後', -1)]
def tla(*hi, note=None): return TLX([1650, 1950], 50, [dict(x, hi=True) if x['y'] in hi else x for x in TA], note=note)
TB = [e(1935, 'タウトが訪れる', '', -1), e(1971, '売らない・貸さない・壊さない', '荻町の住民', 1), e(1976, '国の保存地区に', '', -1), e(1995, '世界遺産に登録', '白川郷・五箇山', 1, dy=-130), e(2020, 'ユネスコ無形文化遺産', '茅葺きの技', -1)]
def tlb(*hi, note=None): return TLX([1930, 2030], 10, [dict(x, hi=True) if x['y'] in hi else x for x in TB], note=note, kicker='守られてきた村')
JPV = {'c': [36.0, 137.5], 'w': 7}
HOKU = {'c': [36.35, 136.9], 'w': 2.2}
SHIRAKAWA = [36.257, 136.906]; GOKAYAMA = [36.42, 136.93]; KANAZAWA = [36.56, 136.66]; TAKAYAMA = [36.146, 137.252]; FUJI = [35.36, 138.73]; TOKYO = [35.68, 139.77]

S = [
 # はじめに (1-26)
 CL('gassho_rain', text=T('隙間だらけの草の束が', 'なぜ雨を通さないのか')),
 CL('gassho_village', text=T('岐阜県', '白川郷')),
 PH('gassho', text=T(None, '合掌造り')),
 CL('gassho_village2', text=T(None, '250年以上前の家も')),
 CL('susuki', text=T(None, '屋根は茅')),
 CL('susuki', text=T('ススキ', 'カリヤス')),
 CL('tile_roof', text=T(None, '瓦のように焼き固めない')),
 CL('thatch_close'),
 CL('thatch_close', text=T(None, '細い茎を束ねて重ねただけ')),
 CARD('茎と茎の間には', 'いくらでも隙間がある'),
 CL('snow_village', text=T(None, '水と雪の土地')),
 BARS('1年に降る雪の合計（平年値）', [('白川郷', 10, '10メートル近く', True)], note='気象庁の平年値（台本による）'),
 CL('snow_deep', text=T(None, '大人の背丈ほどの雪')),
 CL('rain_roof'),
 CL('irori', text=T(None, '囲炉裏の部屋に雨は落ちない')),
 CL('snow_village2', text=T(None, '雪の重みにも耐える')),
 CARD('ドイツの建築家', 'タウト', '1935年に来訪'),
 PH('swiss', text=T(None, 'スイスの山の農家と比べた')),
 PH('gassho2'),
 CARD('謎は雨だけではない'),
 CL('gassho_village', text=T(None, 'いつ、なぜこの山奥で')),
 CARD('確かな記録は', 'ほとんど残っていない'),
 CL('gassho_village2', text=T('今回は', '白川郷 雪国の草の屋根の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 草で葺くということ (27-57)
 CH('01', '草で葺くということ', '茅葺きとは'),
 CL('thatch_work', text=T(None, '茅葺きとはどんな屋根か')),
 CL('thatch_world', text=T(None, '日本だけのものではない')),
 CL('thatch_uk', text=T(None, 'イギリスにもオランダにも')),
 BARS('1800年ごろのイギリス', [('草葺きの建物', 95, '95万棟ほど', True)], note='紹介されている記録（台本による）'),
 CL('thatch_asia', text=T(None, 'アジアにもアフリカにも')),
 CL('thatch_work2', text=T(None, '近くで手に入り、軽い')),
 CL('thatch_world'),
 CL('farmhouse', text=T(None, 'かつての農村の屋根')),
 CL('grass_cut', text=T(None, '村の共有の茅場で草を刈る')),
 CL('grass_bundle', text=T(None, '乾かして束ね、ためておく')),
 CL('grass_bundle'),
 CL('grass_cut'),
 CL('grass_dry', text=T(None, '日と風に当てて乾かす')),
 CL('autumn_mountain', text=T(None, '雪が来る前に')),
 CARD('屋根の丈夫さは', '草を刈る日から決まり始めていた'),
 PH('susuki_plant', text=T('白川郷では', 'カリヤスがよいとされた')),
 PH('susuki_plant', text=T(None, '茎が細く、中が空')),
 CL('rain_roof2', text=T(None, '早く乾くから長くもつ')),
 CL('susuki', text=T(None, '今はススキが多く使われる')),
 CL('gassho_village'),
 pit(),
 pit(),
 PH('gassho_tallp', text=T(None, '草の壁がそびえる')),
 CARD('家の大きさも', '並外れている'),
 sec(),
 sec('silk'),
 sec('attic', atticSub='住まいと仕事場が1つの屋根の下に'),
 tla(1930),
 tla(1930),
 PH('gassho3'),
 # 02 屋根裏にひそむ年月 (58-82)
 CH('02', '屋根裏にひそむ年月', 'いつからあるのか'),
 CL('gassho_village2'),
 tla(1690),
 tla(1690),
 tla(1750),
 CARD('ただし、', 'これは推測である'),
 CARD('正確に考えることは難しい', '（文化庁の資料）'),
 CARD('建てた年を記した記録が', 'ほとんど見つかっていない'),
 CL('ruins', text=T(None, 'すでに姿を消した家も多い')),
 CARD('村人が力を合わせてきた', '証しは残っている'),
 PH('ledger', text=T(None, '葺き替えを手伝った人の名')),
 tla(1792),
 PH('ledger', text=T(None, '誰が茅を何束出したのか')),
 CL('sake', text=T(None, '酒の量まで記されている')),
 GS('yui', '助け合い（模式図）'),
 GS('yui', '助け合い（模式図）'),
 GS('yui', '助け合い（模式図）'),
 GS('yui', '助け合い（模式図）', title='帳面', sub='借りた手を忘れずに返すため'),
 CL('thatch_work', text=T(None, '1軒の力では守れない')),
 CL('rope_make', text=T(None, '刈る・なう・葺く')),
 CL('village_empty'),
 CL('gassho_village'),
 PH('ledger', text=T(None, '200年以上前の墨の文字')),
 CARD('その屋根は', 'どのように組み上げられてきたのか'),
 CARD('工程を', '追ってみよう'),
 # 03 縄と木の枝で結ぶ家 (83-120)
 CH('03', '縄と木の枝で結ぶ家', '大屋根の組み方'),
 CARD('上と下で', '作る人が違っていた'),
 CL('carpenter', text=T('1階の柱や梁', '招かれた専門の大工')),
 CL('carpenter2', text=T(None, '雪の重みに耐える頑丈な箱')),
 CL('roof_frame', text=T(None, '大屋根は村人が組む')),
 frm(1),
 frm(1),
 frm(2),
 frm(2),
 frm(2),
 frm(3),
 CL('branches', text=T('ネソ', 'マンサクの若い枝')),
 CL('rope_tie', text=T(None, 'ねじって、ぐるぐると縛る')),
 frm(3),
 CL('forest', text=T(None, '山の木を、山の枝で結ぶ')),
 CARD('遠くから取り寄せるものは', 'ほとんどなかった'),
 frm(4),
 frm(4),
 CL('roof_frame2', text=T(None, '空が透ける大きな鳥籠')),
 frm(5),
 frm(5),
 GS('sew', '茅を縫う（模式図）'),
 GS('sew', '茅を縫う（模式図）'),
 CL('thatch_work3', text=T(None, '布を縫うように屋根を縫う')),
 GS('sew', '茅を縫う（模式図）'),
 CL('thatch_work3'),
 CL('thatch_work2', text=T(None, '木の道具で根元をたたく')),
 CL('thatch_close', text=T(None, '厚みは数十センチ')),
 CL('thatch_work4', text=T(None, '難しいのは屋根の四隅')),
 CARD('驚かされるのは', 'その速さである'),
 CL('thatch_crowd', text=T('200人もの人が', '片側をおよそ1日で')),
 CL('thatch_crowd'),
 CL('village_meal', text=T(None, '昼の食事を支度する人')),
 CL('sky_clouds', text=T(None, '空が変わらないうちに')),
 CL('rain_roof', text=T(None, 'はがした屋根は雨に裸')),
 CL('thatch_work4'),
 CARD('どれか1つを急げば', '雨はその隙を見逃さない'),
 CARD('この手順を', '最初に思いついたのは誰か'),
 # 04 透明な茅で見えた水の道 (121-157)
 CH('04', '透明な茅で見えた水の道', '雨を防ぐ仕組み'),
 CL('researcher', text=T(None, 'ある研究者の旅から')),
 CARD('1983年', '防水を研究する大学の先生が', '茅葺きの宿に泊まった'),
 CL('irori2', text=T(None, '天井を見上げるうちに')),
 CARD('隙間だらけの屋根が', 'なぜ雨漏りをしないのか'),
 CARD('学術論文は', '見当たらなかった'),
 CL('lab_water', text=T(None, '茅を斜めに葺いて水をかける')),
 CL('rain_roof2', text=T(None, '水は下の端まで流れる')),
 CARD('だが、どこを通っているのかが', 'まるで見えない'),
 CARD('ならば、', '茅を透明にすればいい'),
 CL('glass', text=T(None, '茅と同じ太さのガラスの棒')),
 gl(1),
 gl(2),
 gl(3),
 CARD('ガラスの中で', '水は不思議な動きを見せた'),
 drp(),
 drp(),
 drp(title='水は互いに引き合い、まとまる', sub='隙間を埋めるようにとどまる'),
 drp(),
 gl(2),
 CARD('隙間は', '雨を軒先まで運ぶ', '水の道だった'),
 gl(3),
 gl(3),
 CL('thatch_close'),
 pit(),
 drp(title='きつく縛るほど隙間は狭く', sub='水を抱える力が増す'),
 CL('thatch_work2', text=T(None, '茅をたたき、縄で締め上げる')),
 CL('thatch_work4'),
 CL('thatch_work', text=T(None, '年寄りが指さして教える')),
 CARD('雨漏りのしない屋根が', '正しい屋根だった'),
 CARD('手が答えを', '見つけていた'),
 CARD('だが、ここで', '新しい問いが生まれる'),
 CARD('雨を防ぐだけなら', '薄い屋根でも足りる'),
 CL('farmhouse2', text=T(None, '緩やかな茅葺きは日本中に')),
 PH('gassho_tallp', text=T(None, 'なぜこれほど急で大きな屋根を')),
 th4(),
 th4(),
 # 05 雪を落とす屋根 (158-179)
 CH('05', '雪を落とす屋根', '説 1'),
 th4(hi=0),
 CL('snow_roof', text=T(None, '屋根に積もる雪の重み')),
 GS('snow', '屋根と雪（模式図）'),
 GS('snow', '屋根と雪（模式図）'),
 CL('snow_village'),
 PH('gassho_pair', text=T(None, '多くが同じ方向を向いて建つ')),
 GS('orient', '家の向き（模式図）'),
 GS('orient', '家の向き（模式図）', title='日の力で両側の雪をむらなく解かす'),
 GS('orient', '家の向き（模式図）', wind=True, title='谷の風を正面から受けない向き'),
 CL('snow_night', text=T(None, '雪の夜')),
 CL('irori'),
 CL('snow_night'),
 CL('snow_fall_roof'),
 CL('snow_fall_roof', text=T(None, '屋根の雪が落ちた')),
 CL('irori2'),
 WK(1, 'だが、この説にも', '弱点がある'),
 pit(trend=True),
 CL('snow_deep', text=T(None, '雪は昔から降っていた')),
 WK(1, '雪だけが理由なら', 'なぜ最初から急にしなかったのか'),
 MP(JPV, '雪の深い土地', pins=[PL(SHIRAKAWA, '白川郷', hi=True), PL(TAKAYAMA, '高山'), PL(KANAZAWA, '金沢')]),
 WK(1, '同じ形の家が', 'どこにでも生まれたわけではない'),
 # 06 蚕の眠る場所 (180-202)
 CH('06', '蚕の眠る場所', '説 2'),
 th4(hi=1),
 PH('valley', text=T(None, '米を作れる平らな土地が少ない')),
 CL('mulberry', text=T(None, '桑はよく育った')),
 CL('silk_cocoon', text=T(None, '繭から絹糸')),
 CL('silk_reel', text=T(None, '軽くて高く売れる品')),
 CL('silkworm', text=T(None, '蚕を飼うには広い場所がいる')),
 PH('silk_print', text=T(None, '棚を何段も並べる')),
 sec('silk', atticSub='屋根裏を何層にも仕切る'),
 sec('attic', atticSub='両端の窓から光と風'),
 sec('smoke'),
 CARD('合掌造りが広まった主な理由は', '養蚕に適していたこと', '（国の解説資料）'),
 pit(trend=True, trendText='養蚕が盛んになった流れとよく合う'),
 PH('attic', text=T(None, '初夏の屋根裏')),
 CL('silkworm2'),
 CL('silkworm', text=T(None, '桑の葉を食べる音')),
 PH('silk_print2'),
 CL('rain_roof'),
 CL('silkworm2'),
 WK(2, 'だが、この説にも', '弱点がある'),
 tla(1870),
 tla(1690, 1870),
 WK(2, '養蚕が屋根を大きくしても', '最初の形を生んだとまでは', '言い切れない'),
 # 07 床の下の仕事 (203-226)
 CH('07', '床の下の仕事', '説 3'),
 th4(hi=2),
 sec('pit'),
 CARD('塩硝', '火薬の原料になる白い結晶'),
 MP(HOKU, '白川郷と五箇山', pins=[PL(SHIRAKAWA, '白川郷', hi=True), PL(GOKAYAMA, '五箇山', hi=True), PL(KANAZAWA, '金沢（加賀藩）')]),
 ens(1),
 ens(2),
 ens(4),
 CL('rain_roof2', text=T(None, '塩硝は水に溶けやすい')),
 CARD('雨や雪の入らない場所で', '作らなければならない'),
 sec('pit'),
 CARD('最も説得力のある説', '（文化庁の資料）'),
 CL('pack_horse', text=T(None, '加賀藩をはじめ各地の藩や商人へ')),
 CL('snow_village2'),
 PH('wada', text=T('和田家', '塩硝の取り引きと養蚕で栄えた')),
 ens(1),
 CL('irori'),
 ens(2),
 CL('mountain_pass', text=T(None, '峠を越えて売られていく')),
 CARD('待つことも', '仕事のうちだった'),
 WK(3, 'だが、この説にも', '弱点がある'),
 WK(3, '塩硝づくりに必要なのは', '広い床'),
 WK(3, '家が大きくなった理由は説明できても', '屋根が急になった理由までは'),
 pit(),
 # 08 大きな家族の家 (227-247)
 CH('08', '大きな家族の家', '説 4'),
 th4(hi=3),
 CL('family', text=T(None, '1つの家に何十人もの家族')),
 CL('rice_mountain', text=T(None, '田畑が少ない')),
 CARD('分ければ', 'どの家も食べていけない'),
 CL('family2', text=T(None, '同じ屋根の下で力を合わせる')),
 PH('family_photo', text=T('明治のころ', '大家族の暮らしを伝えた')),
 CL('family_meal', text=T(None, '部屋も食べ物の置き場もいる')),
 CL('thatch_crowd'),
 CARD('大きな家と大きな家族', 'いかにも似合いの組み合わせ'),
 CL('irori2', text=T(None, '夕暮れの囲炉裏')),
 CL('family_meal'),
 CL('family_meal2'),
 CL('silkworm'),
 CL('beams', text=T(None, '煙に黒くなった太い梁')),
 WK(4, 'だが、この説にも', '弱点がある'),
 WK(4, '大家族の暮らしは', '限られた集落だけ'),
 CL('gassho_village2'),
 WK(4, '大家族だけを理由とする見方は', 'とられていない'),
 CARD('家が大きいから大勢で住めたのか', '大勢で住むから家が大きくなったのか'),
 CARD('どちらが先かも', 'わからない'),
 # 09 決着はついていない (248-319)
 CH('09', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 CARD('どれか1つでは', 'ないのかもしれない'),
 th4(hi=[0, 2]),
 th4(hi=[1]),
 CL('thatch_work'),
 CL('gassho_village'),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、誠実に言えることの全てである。'),
 CARD('この風景は', '一度消えかけている'),
 CL('train', text=T('昭和の中ごろ', '村を離れる人が増えた')),
 CL('modern_town'),
 CL('thatch_work3', text=T(None, '葺き替えには大勢の手')),
 BARS('荻町の合掌造り（1971年）', [('かつて', 100, '', False), ('1971年', 50, '半分にまで減る', True)], note='台本による'),
 tlb(1971),
 CARD('売らない', '貸さない', '壊さない'),
 CARD('たった3つの', '短い決まり'),
 CL('gassho_village2', text=T(None, '約束が風景をつなぎとめた')),
 tlb(1976),
 tlb(1995),
 tlb(2020),
 CL('grass_cut', text=T(None, '草を刈り、束ね、縫いとめる')),
 CL('thatch_work4'),
 CL('gassho_village'),
 CARD('とはいえ', '守る苦労は続いている'),
 CL('fire', text=T(None, '草の屋根は火に弱い')),
 CL('water_cannon', text=T('59基の放水銃', '年に一度いっせいに点検')),
 CL('patrol', text=T(None, '見回りは毎日')),
 CL('irori'),
 sec('smoke'),
 BARS('屋根がもつ年数（村の説明）', [('かつて', 60, '50〜60年', False), ('今', 30, '30年あまり', True)]),
 CARD('便利になった暮らしが', '草の寿命を縮めている'),
 CL('thatch_work2', text=T(None, '葺く人の手も足りない')),
 CL('thatch_work3', text=T(None, '地元の会社の力も借りる')),
 MP(JPV, 'ススキの来る道', pins=[PL(FUJI, '富士山のあたり'), PL(SHIRAKAWA, '白川郷', hi=True)]),
 CARD('草と人がそろわなければ', '続かない'),
 CL('thatch_crowd', text=T(None, '葺き替えの日には人が集まる')),
 CL('thatch_work'),
 CL('thatch_work4'),
 PH('ledger'),
 CL('farmhouse2'),
 CL('farmhouse3'),
 CL('doma', text=T(None, '昼でも薄暗い土間')),
 CL('beams', text=T(None, '煙の染みついた柱')),
 CL('summer_house'),
 CL('rain_eaves', text=T(None, '軒先からしずくの落ちる音')),
 CL('irori2'),
 sec('smoke'),
 CL('tile_roof', text=T(None, '瓦や金属は雨をはじく')),
 drp(title='茅は雨を受け止め、そっと軒先へ', sub=''),
 CARD('すごいと声高に言う', '必要はないのかもしれない'),
 CL('irori'),
 CL('snow_night'),
 CL('gassho_village2'),
 CL('thatch_close'),
 CL('thatch_crowd'),
 CL('thatch_crowd'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('茅葺きの家で育ったかたや', '葺き替えを手伝ったかたのお話も'),
 CL('rain_eaves', text=T(None, '雨の日にこそ軒先を')),
 drp(),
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
CHK = {27: '01', 58: '02', 83: '03', 121: '04', 158: '05', 180: '06', 203: '07', 227: '08', 248: '09'}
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
ALWAYS = {'timeline', 'bars', 'gassho'}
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
       'title': '白川郷 雪国の草の屋根の謎', 'title_en': 'Shirakawa-go: Why Does a Roof of Grass Keep Out the Rain?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　文化庁の資料、気象庁の平年値、白川村の説明ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '屋根の勾配・断面・骨組み・ガラス棒の実験・家の向き・塩硝づくりなどの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、寸法の一部は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
