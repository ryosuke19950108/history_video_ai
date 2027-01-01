#!/usr/bin/env python3
"""Scene assignment for 錦帯橋 (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt), in order → scenes.json.
Layouts: index.html `L.*` (kintai is this film's addition: bridge elevation, pier, timber stacking, fittings,
braces, load path, the four theories' bridges — schematics without figures).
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


def KT(mode, kicker=None, **kw): return {'layout': 'kintai', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def br(hi=None, **kw): return KT('bridge', '錦帯橋のかたち（模式図）', hi=hi, **kw)
def stk(n=11, **kw): return KT('stack', '迫り出し（模式図）', n=n, **kw)
def bnd(hi=None, **kw): return KT('bind', '木をつなぐ部材（模式図）', hi=hi, **kw)
def kur(hi=None, **kw): return KT('kuragi', '鞍木と助木（模式図）', hi=hi, **kw)
def cmp(**kw): return KT('compare', '平成の実験（模式図）', **kw)
def lod(**kw): return KT('load', '力の流れ（模式図）', **kw)
TH4 = [{'k': '説 1', 'name': '湖に浮かぶ\n橋の絵'}, {'k': '説 2', 'name': '谷をまたぐ\n猿橋'}, {'k': '説 3', 'name': '長崎の\n眼鏡橋'}, {'k': '説 4', 'name': '岩国の\n大工の技'}]
def th4(kicker='木のアーチはどこから来たのか', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, bg=kw.pop('bg', None), **kw)
N4 = ['湖の橋の絵', '猿橋', '長崎の眼鏡橋', '岩国の大工の技']
def WK(n, *lines): return CARD(*lines, kicker=f'説 {n} · {N4[n - 1]}')
def TLX(axis, step, events, fmt='year', note=None, kicker='錦帯橋のはじまり'): return {'layout': 'timeline', 'kicker': kicker, 'axis': axis, 'step': step, 'events': events, 'fmt': fmt, 'note': note}
def e(y, label, sub, side, hi=False, dy=0): return {'y': y, 'label': label, 'sub': sub, 'side': side, 'hi': hi, 'dy': dy}
TA = [e(1639, '橋があった記録', '岩国市の記録', -1), e(1659, '架けた橋が流される', '1657年に架橋', 1), e(1673, '錦帯橋が完成', '6月着工・10月完成', -1), e(1674, '洪水で流され架け直す', '', 1), e(1699, '最も古い構造の図面', '', -1)]
def tla(*hi, note=None): return TLX([1630, 1710], 10, [dict(x, hi=True) if x['y'] in hi else x for x in TA], note=note)
TB = [e(1673, '創建', '江戸時代', -1), e(1950, 'キジア台風で流失', '276年目', 1), e(1953, '木の橋で再建', '', -1), e(2001, '平成の架け替え', '3年がかり', 1), e(2050, '次の架け替え（見込み）', '2050年代の初め', -1)]
def tlb(*hi, note=None): return TLX([1650, 2070], 50, [dict(x, hi=True) if x['y'] in hi else x for x in TB], note=note, kicker='錦帯橋の歩み')
TC = [e(1664, '西湖の書物が届く', '独立の縁で', -1), e(1667, '九郎右衛門が猿橋を調べる', '山梨', 1), e(1672, '九郎右衛門が長崎へ', '', -1), e(1673, '錦帯橋が完成', '', 1)]
def tlc(*hi, note=None): return TLX([1660, 1676], 2, [dict(x, hi=True) if x['y'] in hi else x for x in TC], note=note, kicker='九郎右衛門がたどった年（伝えられる説）')
JPV = {'c': [34.3, 134.2], 'w': 13}
WJ = {'c': [33.9, 131.6], 'w': 6}
EA = {'c': [31.5, 126.0], 'w': 24}
IWAKUNI = [34.166, 132.178]; NAGASAKI = [32.750, 129.878]; SARUHASHI = [35.615, 138.985]; EDO = [35.68, 139.77]; OMI = [35.02, 136.0]; HANGZHOU = [30.25, 120.15]; YAMAGUCHI = [34.18, 131.47]

S = [
 # はじめに (1-24)
 CL('kintai_open', text=T('木の橋なのに', 'なぜ下に柱が1本もないのか')),
 MP(WJ, '山口県岩国市', pins=[PL(IWAKUNI, '岩国', hi=True)]),
 PH('kintai_print', text=T('山口県岩国市', '錦帯橋')),
 br(hi='arch'),
 br(hi='span'),
 br(hi='span', names=False),
 CL('timber', text=T(None, '木はまっすぐ伸びる')),
 CL('timber'),
 CL('logs', text=T('35メートルの丸太', 'そう簡単には手に入らない')),
 CL('bridge_posts', text=T('ふつうの木の橋', '川に杭を打ち、短い木を渡す')),
 CL('bridge_posts'),
 CL('stone_arch', text=T(None, '石のアーチは世界の各地に')),
 PH('aqueduct', text=T('古代ローマ', '谷をまたぐ水の道')),
 PH('megane', text=T('長崎', '石の眼鏡橋')),
 CL('carpenter', text=T('岩国の大工', '同じ弓の形を木で')),
 CL('edo_town', text=T('1673年', '江戸時代の初め')),
 CL('river', text=T('276年', '洪水に流されなかった')),
 CL('flood', text=T(None, '暴れ川・錦川')),
 CL('kintai_open'),
 CARD('木のアーチをどう考え出したのか', '伝える記録は残っていない'),
 CL('river2', text=T('今回は', '錦帯橋 木の橋の謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 流される橋 (25-51)
 CH('01', '流される橋', 'なぜ橋が必要だったのか'),
 CL('river2'),
 PH('iwakuni_map', text=T('岩国の町', '錦川で2つに分かれていた')),
 CL('castle', text=T('山の側', '領主の館と上級の武士の屋敷')),
 CL('edo_town', text=T('向かい側', 'ほかの武士や町の人々')),
 CL('samurai'),
 CL('crowd_bridge', text=T(None, '橋は町をつなぐ背骨')),
 CL('flood2'),
 br(hi='width', names=False),
 CL('rain', text=T(None, '山に大雨が降れば')),
 tla(1639),
 CL('flood'),
 tla(1659),
 CL('ferry', text=T('橋が流されるたび', '渡し舟に頼った')),
 CL('ferry', text=T(None, '2艘の舟だけで')),
 CL('flood3', text=T(None, '水が増えれば舟も出せない')),
 CL('night_lights'),
 KT('posts', '流された理由（模式図）'),
 KT('posts', '流された理由（模式図）'),
 KT('posts', '流された理由（模式図）', fail=True),
 CL('flood3'),
 PH('kikkawa', text=T('3代目の領主', '吉川広嘉')),
 CARD('川の中の柱を減らせばいい'),
 CARD('柱を減らせば', '橋の木は長い距離を渡らなければならない'),
 CARD('柱を立てれば流される。'),
 CARD('柱をなくせば届かない。'),
 CL('river3'),
 # 02 1673年の秋 (52-84)
 CH('02', '1673年の秋', '完成、そして流失'),
 tla(1673),
 CL('stonework', text=T('6月 橋脚の工事', '10月 完成')),
 CL('stonework', text=T(None, 'わずか3か月あまり')),
 br(show=['piers'], names=False, note='石を積んだ4つの橋脚（模式図）'),
 KT('piertop', '橋脚（模式図）'),
 br(show=['piers', 'arches'], hi='arch'),
 br(hi='ends'),
 CL('kintai_open'),
 CL('flood'),
 tla(1674),
 CL('flood2', text=T(None, '完成から8か月ほど')),
 CL('river3'),
 CARD('無謀な思いつきだったと', '言われただろう'),
 CL('carpenter2', text=T(None, '同じ年のうちに架け直す')),
 CL('carpenter2'),
 KT('piertop', '橋脚のまわり（模式図）', stones=True),
 CL('stonework2', text=T('石積みの技を学ぶ', '2人の家臣を近江へ')),
 MP(JPV, '近江', pins=[PL(IWAKUNI, '岩国'), PL(OMI, '近江（今の滋賀県）', hi=True)]),
 CL('stonework2', text=T(None, '川底の守りをいっそう固める')),
 CL('kintai_open', text=T('276年', '流されずに立ち続けた')),
 PH('kintai_photo', text=T('明治から昭和へ', '川の上にあった錦帯橋')),
 CL('timber2'),
 CARD('アーチの橋は', 'およそ20年に一度', '架け替えられてきた'),
 CL('rain2', text=T(None, '雨に濡れ、日に焼かれて傷む')),
 CL('carpenter3', text=T(None, '傷みきる前に新しくする')),
 CARD('276年とは', '橋を守り続けた人々の時間'),
 PH('daimyo_bridge', text=T('江戸時代', '渡れたのは武士や許された商人')),
 PH('kintai_print2'),
 CL('crowd_bridge', text=T(None, '誰もが渡れるように')),
 CL('school', text=T(None, '買い物や通学の道に')),
 CARD('その木は', 'どのように組まれているのか'),
 PH('kintai_under', text=T(None, '橋の裏側へ')),
 # 03 少しずつ迫り出す木 (85-156)
 CH('03', '少しずつ迫り出す木', '錦帯橋の組み方'),
 PH('kintai_under', text=T('下から見上げると', '太い弓の骨組みが5本')),
 CL('timber3', text=T(None, '1本の木を曲げたものではない')),
 CL('timber3', text=T(None, 'まっすぐな角材')),
 BARS('角材の大きさ', [('太さ（一辺）', 0.17, '17センチあまり', False), ('長さ', 8, '6〜8メートル', True), ('アーチの幅', 35, 'およそ35メートル', False)]),
 BARS('角材の大きさ', [('太さ（一辺）', 0.17, '17センチあまり', False), ('長さ', 8, '6〜8メートル', True), ('アーチの幅', 35, 'およそ35メートル', False)]),
 CL('forest', text=T(None, '思いのほか細い木')),
 CL('forest', text=T(None, 'アカマツとケヤキ')),
 CARD('この短い木で', 'どうやって35メートルを渡るのか'),
 CARD('工夫は', '重ね方にあった'),
 stk(1, lab=False),
 stk(2),
 stk(2),
 stk(2),
 stk(4),
 stk(6, wedge=False),
 stk(11, start=.2, per=.05),
 stk(11, start=.1, per=.03),
 stk(11, start=.1, per=.03),
 stk(11, start=.1, per=.35),
 CL('carpenter4', text=T(None, 'まっすぐな木だけで曲線を')),
 stk(both=True, start=.1, per=.05, lab=False),
 stk(both=True, start=.05, per=.02, key=True, keyAt=1.0, lab=False),
 stk(both=True, start=.05, per=.02, key=True, keyAt=.2, lab=False),
 bnd('dabo'),
 bnd('dabo'),
 bnd('band'),
 CL('blacksmith', text=T(None, '鉄もまた陰で大切な役目')),
 bnd('kasugai', count=True),
 kur('kuragi'),
 kur('kuragi'),
 kur('suke'),
 kur(later=True),
 kur(later=True),
 CL('saw', text=T(None, '狂いが許されない')),
 CL('saw', text=T('のこぎりの刃1枚の厚み', '橋の高さが5ミリ変わる')),
 CL('plane'),
 CL('carpenter5', text=T(None, 'いきなり川の上では組まない')),
 CL('carpenter5', text=T(None, 'まず陸の上で一度組む')),
 CL('carpenter5', text=T(None, '陸組み')),
 CL('carpenter6'),
 CL('carpenter6', text=T(None, '解いて川へ運び、組み上げる')),
 CL('river3'),
 stk(both=True, start=.05, per=.02, key=True, keyAt=.2, lab=False),
 stk(both=True, start=.05, per=.02, key=True, keyAt=.2, lab=False),
 CARD('これほどの仕組みを', '1人の頭の中だけで', '思い描けるものだろうか'),
 CL('engineers', text=T(None, '現代の技術者たち')),
 CL('engineers', text=T('昭和の半ばから', '大学の研究者とともに')),
 CL('engineers2', text=T('5年に一度', 'たわみや揺れを測る')),
 CL('crowd_bridge2', text=T(None, '重りの役目は人が務める')),
 CL('students', text=T('地元の高校生', 'およそ120人')),
 CL('students'),
 CL('sandbags', text=T(None, '土を詰めた袋を載せる試験')),
 lod(sand=True),
 CL('engineers2', text=T('平成の架け替え', 'さらに踏み込んだ実験')),
 cmp(),
 cmp(),
 cmp(),
 cmp(),
 CL('carpenter3', text=T(None, '力任せに固めたのではない')),
 CARD('細い木を', '効くところにだけ足した'),
 CL('walk_bridge'),
 CL('engineers', text=T('早稲田大学の研究', 'まぎれもないアーチ')),
 lod(),
 lod(),
 CARD('強さの理由がわかっても', '始まりの謎は解けない'),
 tla(1699),
 tla(1699),
 CARD('どんな話し合いがあり', '何度失敗したのか'),
 CARD('それを語る紙は', '見つかっていない'),
 th4(),
 th4(),
 # 04 湖に浮かぶ橋の絵 (157-181)
 CH('04', '湖に浮かぶ橋の絵', '説 1'),
 th4(hi=0),
 PH('kikkawa'),
 MP(EA, '明から渡ってきた僧', pins=[PL(HANGZHOU, '杭州・西湖'), PL(NAGASAKI, '長崎'), PL(IWAKUNI, '岩国', hi=True)]),
 PH('ming_monk', text=T('独立', '書にも医術にも通じた')),
 CL('river_evening'),
 PH('westlake', text=T('中国の名勝', '西湖を紹介した書物')),
 tlc(1664),
 PH('westlake2', text=T(None, '島から島へ渡された橋')),
 KT('island', '考え方（模式図）', stage=1),
 KT('island', '考え方（模式図）', stage=2),
 KT('island', '考え方（模式図）', stage=2),
 CL('lamp', text=T(None, '灯の下で本を開く')),
 CL('river_evening'),
 PH('westlake3'),
 PH('westlake3'),
 CL('lamp'),
 PH('westlake', text=T(None, '本の写しは今も岩国に')),
 CARD('最もよく知られた説'),
 WK(1, 'だが、この説にも', '弱点がある'),
 PH('westlake2', text=T(None, '描かれていたのは石の橋')),
 WK(1, '島を造る考えは説明できても', '木でアーチを組む方法は', '教えてくれない'),
 WK(1, '錦帯橋のもとになった木の橋は', '中国には見当たらない'),
 CARD('絵は扉を開いた。'),
 CARD('扉の向こうの道までは', '描かれていなかった'),
 # 05 谷をまたぐ橋 (182-207)
 CH('05', '谷をまたぐ橋', '説 2'),
 PH('saruhashi', text=T('山梨', '猿橋')),
 CL('gorge', text=T(None, '深い谷に架かる木の橋')),
 CL('gorge'),
 KT('saruhashi', '猿橋（模式図）'),
 KT('saruhashi', '猿橋（模式図）'),
 KT('saruhashi', '猿橋（模式図）'),
 KT('saruhashi', '猿橋（模式図）'),
 stk(6, wedge=False, lab=False),
 stk(11, start=.1, per=.03),
 CARD('手がかりもある'),
 tlc(1667),
 MP(JPV, '甲斐の国', pins=[PL(EDO, '江戸'), PL(SARUHASHI, '猿橋', hi=True), PL(IWAKUNI, '岩国')]),
 PH('saruhashi'),
 CL('gorge2', text=T(None, '谷底から見上げる')),
 PH('saruhashi2'),
 CL('writing'),
 CL('travelers'),
 PH('saruhashi2'),
 WK(2, 'だが、この説にも', '弱点がある'),
 KT('saruhashi', '猿橋（模式図）', hi='rock'),
 KT('saruhashi', '猿橋（模式図）', hi='rock'),
 CL('river_bed', text=T(None, '錦川の河原に岩はない')),
 br(names=False, note='岩国では川の中で橋を何度もつなぐ（模式図）'),
 WK(2, '力の支え方を比べると', '2つの橋は別のもの'),
 CARD('似ているのは姿であって', '仕組みではなかった'),
 # 06 長崎の石の弓 (208-233)
 CH('06', '長崎の石の弓', '説 3'),
 PH('megane', text=T('長崎', '眼鏡橋')),
 PH('megane2', text=T('1634年', '石のアーチ橋')),
 KT('megane', '眼鏡橋（模式図）', stage=1),
 CL('stone_arch2', text=T(None, '中国から伝わった技')),
 tlc(1672),
 CL('port', text=T('表向きの用事', '領主の薬を買う')),
 CARD('薬のためだけに', '橋の技術者を送るとは', '考えにくい'),
 PH('megane'),
 CARD('眼鏡橋には', '猿橋にない特徴があった'),
 KT('megane', '眼鏡橋（模式図）', stage=1),
 KT('megane', '眼鏡橋（模式図）', stage=2),
 KT('megane', '眼鏡橋（模式図）', stage=3),
 br(names=False),
 CL('port2'),
 CL('port2', text=T(None, '異国の言葉が行き交う町')),
 CL('stones_hand'),
 CL('stones_hand', text=T(None, '押せば締まる')),
 CL('stone_arch2'),
 CL('sunset'),
 WK(3, 'だが、この説にも', '弱点がある'),
 WK(3, '何を見てきたのかを記した', '報告は見つかっていない'),
 CL('stonework3', text=T(None, '四角い石を隙間なく並べる')),
 CL('stonework3', text=T(None, '石は押す力に強い')),
 WK(3, '細くて軽い木を同じように並べても', '橋にはならない'),
 CARD('弓の形は借りられても', '木で弓を作る方法は', '長崎にもなかった'),
 # 07 岩国の大工の手 (234-257)
 CH('07', '岩国の大工の手', '説 4'),
 th4(hi=3),
 CL('carpenter', text=T(None, '足元の技を組み合わせた')),
 CL('castle2', text=T('江戸時代の初め', '城造りの技が熟したころ')),
 KT('skills', '当時の技（模式図）', hi=0),
 KT('skills', '当時の技（模式図）', hi=1),
 CL('temple_eaves', text=T(None, '短い木を迫り出して軒を支える')),
 CL('shipwright', text=T('船大工', 'まっすぐな板から丸みを')),
 KT('skills', '当時の技（模式図）', join=True),
 CL('river3'),
 CARD('当時の技術を組み合わせ', '試行錯誤の末に考え出した', '（山口県・岩国市の報告書）'),
 CL('workshop', text=T(None, '作業小屋の夜')),
 CL('workshop'),
 stk(3, start=.1, per=.5, lab=False, wedge=False),
 CARD('3つ目で崩れた。'),
 stk(5, start=.1, per=.5, lab=False),
 stk(5, start=.0, per=.02, lab=False),
 CL('lamp'),
 WK(4, 'だが、この説にも', '弱点がある'),
 WK(4, '城造りの技も大工の技も', '岩国だけのものではなかった'),
 CL('carpenter2', text=T(None, '日本中に腕のいい職人')),
 CARD('この形の橋は', 'ほかの土地に広まらなかった'),
 CARD('なぜ岩国にしか', '現れなかったのか'),
 CL('river3'),
 # 08 決着はついていない (258-273)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 th4(hi=[0, 1, 2, 3]),
 th4(hi=[0, 1, 2]),
 tlc(1664, 1667, 1672),
 CL('carpenter4', text=T(None, '木と鉄で結び合わせる大工')),
 CL('kintai_open'),
 PH('euro_bridge', text=T('ヨーロッパ', '1700年代の終わりごろ')),
 CARD('岩国の木のアーチは', '100年ほど早い'),
 CL('mist', text=T(None, '川霧の向こうに')),
 CARD('諸説あり、', 'まだ解明されていない。'),
 CARD('これが今、誠実に言えることの全てである。'),
 # 09 市民が選んだ木の橋 (274-304)
 CH('09', '市民が選んだ木の橋', '1950年・1953年・平成'),
 tlb(1950),
 CL('typhoon', text=T('キジア台風', '錦川が激しく増水')),
 CL('flood_damage', text=T(None, '石の橋脚が崩れ、橋は濁流に')),
 CL('gravel', text=T(None, '山が荒れ、川の砂利が採られた')),
 CL('flood_damage'),
 CL('town_meeting', text=T(None, '町で議論が起きた')),
 CL('cars', text=T(None, '車の時代')),
 CL('concrete', text=T(None, 'コンクリートの橋に')),
 CARD('もっともな意見だった。'),
 CARD('木の橋を取り戻したい'),
 tlb(1953),
 KT('pier53', '再建された橋脚（模式図）'),
 CARD('守るために変えるところと', '決して変えないところ'),
 CL('carpenter6'),
 CL('walk_bridge', text=T(None, '木の段を踏む音')),
 tlb(2001),
 CL('carpenter7', text=T('2001年から', '3年がかりの工事')),
 CL('carpenter7'),
 CL('apprentice', text=T(None, '昭和の再建に加わった職人')),
 CL('apprentice'),
 CL('apprentice2', text=T(None, '手から手へ技を渡す')),
 CL('timber4', text=T(None, '木を観る')),
 CL('timber4'),
 CL('apprentice2'),
 CL('blacksmith', text=T(None, '鍛冶の職人も少なくなった')),
 tlb(2050),
 CL('forest2', text=T(None, 'ヒノキやケヤキを植える')),
 CL('forest2', text=T(None, '木が育つのを待つ時間まで')),
 stk(both=True, start=.05, per=.15, key=True, lab=False),
 PH('kintai_print2', text=T(None, '骨格は江戸の図面と変わらない')),
 CL('walk_bridge2'),
 CL('walk_bridge2'),
 CL('walk_bridge3', text=T(None, 'こつこつと乾いた音')),
 CL('river4'),
 CL('tourists'),
 stk(both=True, start=.05, per=.02, key=True, keyAt=.2, lab=False),
 CL('crowd_bridge'),
 CL('crowd_bridge'),
 CL('river4'),
 CL('river4'),
 CL('crowd_bridge2'),
 CL('flood'),
 CL('carpenter7'),
 stk(both=True, start=.05, per=.2, key=True, lab=False),
 CL('apprentice'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('錦帯橋を渡った思い出や', '大工の仕事のお話も'),
 CL('river4'),
 CL('kintai_open'),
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
CHK = {25: '01', 52: '02', 85: '03', 157: '04', 182: '05', 208: '06', 234: '07', 258: '08', 274: '09'}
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
ALWAYS = {'timeline', 'bars', 'kintai'}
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
       'title': '錦帯橋 木のアーチはどこから来たのか', 'title_en': 'Kintai Bridge: Where Did the Wooden Arch Come From?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '数値　岩国市・山口県の報告書、岩国市の資料ほか（台本による）',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする品や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   '橋の側面・橋脚・迫り出し・部材・鞍木・力の流れ・猿橋・眼鏡橋などの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、寸法の一部は目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
