#!/usr/bin/env python3
"""Scene assignment for 日本のかんな (handbook 11-3 step 2), written by Claude Code in the session.
One entry per sentence of lines.json (script.txt; the five one-word steps joined into one line), in order → scenes.json.
Layouts: index.html `L.*` (kanna is this film's addition: push vs pull on a board, a plane in cross-section (blade, mouth, shaving, sole, chip breaker, mallet),
a shaving against a tissue and over newsprint, the spear plane and its ripples, laminated steel and iron (forge, quench, the hollow back, stones), wood fibres
with and against the grain, pushed and pulled saws, the branching of plane types, the two Eurasian traditions, low and high work, tools that work toward the body —
all schematics without figures; aizome (chain) is reused from the 阿波藍 film). Pictures and film: public domain / CC0 only; photos are chosen by role (roles.py)."""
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

def KN(mode, kicker=None, **kw): return {'layout': 'kanna', 'mode': mode, 'kicker': kicker, 'bg': kw.pop('bg', None), **kw}
def one(l, y=240, s=40):   # all labels on one line, top centre (subtitles sit lower, at about y 986)
    ls = [v if isinstance(v, str) else v[0] for v in l]; hi = any(not isinstance(v, str) and v[1] for v in l)
    return [LB('　'.join(ls), 960, y, s=s, hi=hi, al='center')] if ls else []
def dr(which='both', *l, k='かんなの向き（模式図）', **kw): return KN('dir', k, which=which, labels=one(l, 250), **kw)
def sw(which='both', *l, k='のこぎりの向き（模式図）', **kw): return KN('dir', k, which=which, saw=1, labels=one(l, 250), **kw)
def pl(*l, k='かんなの断面（模式図）', **kw): return KN('plane', k, labels=one(l, 250), **kw)
def thin(*l, k='削りくずの薄さ（模式図）', **kw): return KN('thin', k, labels=one(l, 250), **kw)
def news(*l, k='透ける削りくず（模式図）', **kw): return KN('thin', k, news=1, labels=one(l, 250), **kw)
def yari(*l, k='やりがんな（模式図）', **kw): return KN('yari', k, labels=one(l, 250), **kw)
def waves(*l, k='やりがんなの跡（模式図）', **kw): return KN('yari', k, waves=1, labels=[LB(v if isinstance(v, str) else v[0], 1240, 440 + i * 70, s=44, hi=not isinstance(v, str)) for i, v in enumerate(l)], **kw)
def bl(*l, k='かんなの刃（模式図）', **kw): return KN('blade', k, labels=one(l, 250), **kw)
STONES = [{'n': '粗い砥石', 'c': '#8C6E58'}, {'n': '中くらいの砥石', 'c': '#B49A7C'}, {'n': '細かい砥石', 'c': '#D9CDB8'}]
def stones(*l, **kw): return KN('blade', '刃を研ぐ（模式図）', stones=STONES, labels=one(l, 250), **kw)
def ura(*l, **kw): return KN('blade', '刃の裏（模式図）', ura=1, labels=one(l, 250), **kw)
def gr(*l, k='木の繊維と刃（模式図）', **kw): return KN('grain', k, labels=one(l, 250), **kw)
def saw(*l, k='のこぎりの刃（模式図）', **kw): return KN('saw', k, labels=one(l, 250), **kw)
def branch(*l, **kw): return KN('branch', 'かんなの枝分かれ（模式図）', labels=one(l, 250), **kw)
def flows(**kw): return KN('flows', 'ユーラシアの仕上げの道具（模式図）', **kw)
def low(*l, **kw): return KN('low', '仕事をする高さ（模式図）', labels=one(l, 250), **kw)
def tools(*l, **kw): return KN('tools', '日本の大工道具（模式図）', labels=one(l, 250), **kw)

TH4 = [{'k': '説 1', 'name': '足で踏ん張る\n体'}, {'k': '説 2', 'name': '床の上の\n仕事場'}, {'k': '説 3', 'name': '柔らかい木と\n厚い刃'}, {'k': '説 4', 'name': '引いて切る\n道具たち'}]
def th4(kicker='日本のかんなが引かれる理由', hi=None, **kw): return THEO(kicker, TH4, hi=[hi] if isinstance(hi, int) else hi, **kw)
def WK(n, name, *lines): return CARD(*lines, kicker=f'説 {n} · {name}')
STEPS = [{'label': '打つ', 'sub': '鉄と鋼', 'col': '#C8643A'}, {'label': '研ぐ', 'sub': '粗→細', 'col': '#B49A7C'}, {'label': '台を\n整える', 'sub': '底を削り直す', 'col': '#B48A58'},
         {'label': '刃を\n出す', 'sub': '木槌で叩く', 'col': '#8D959D'}, {'label': '引く', 'sub': '同じ力・速さ', 'col': '#E8C25A'}]
def steps(hi=None, **kw): return AZ('chain', '薄い削りくずが生まれるまで', steps=STEPS, hi=hi, dt=.25, **kw)
ROOT = [{'label': '低い\n姿勢', 'sub': '床に近い暮らし', 'col': '#8A6A48'}, {'label': '引く\n力', 'sub': '体の使い方', 'col': '#C8643A'}, {'label': '軟らかい木\n鋭い刃', 'sub': 'ヒノキ・スギ', 'col': '#D9BC8C'},
        {'label': '引く\nのこぎり', 'sub': '道具の向き', 'col': '#8D959D'}]
def roots(hi=None, **kw): return AZ('chain', '4つの説をつなぐと', steps=ROOT, hi=hi, dt=.3, **kw)
EHOR = ev(670, '法隆寺', '飛鳥時代の木の建物', 1); EKAS = ev(1309, '春日権現験記絵', '鎌倉時代の終わり近く', -1); E1590 = ev(1590, '最古の台がんな', '16世紀の終わりごろ', 1)
E1700 = ev(1680, '26種類に枝分かれ', '17〜19世紀', -1); EMEIJI = ev(1890, '裏金のかんな', '明治時代に広まる', 1); E1996 = ev(1996, '三木の大工道具', '国の伝統的工芸品（平成8年）', -1)
ALL = [EHOR, EKAS, E1590, E1700, EMEIJI, E1996]
def ktl(*which, evs=None): return TL('日本のかんなの歩み', [600, 2050], 100, [hi_(e) if e in which else e for e in (evs or ALL)])
KINKI = {'c': [34.8, 135.4], 'w': 7}
MIKI = [34.80, 134.99]; KOBE = [34.69, 135.20]; HORYU = [34.61, 135.73]; NARA = [34.68, 135.83]
S = [
 # はじめに (1-22)
 PH('hero_plane', text=T('日本の大工は', 'なぜかんなを手前に引くのか')),
 dr('push', hi=0),
 CL('push_plane', text=T(None, '体の重みを乗せて押し出す')),
 PH('west_book', text=T('英語の木工の本でも', '押すのが当たり前')),
 dr('both', hi=1),
 dr('both', ('向きがまるで逆', 1)),
 PH('shavings', text=T('その引くかんなが', '削り出すものは尋常ではない')),
 CL('jp_plane', text=T('毎年、削りくずの薄さを競う', '全国大会')),
 CARD('優勝はたいてい', '厚さ3マイクロメートルほど'),
 CARD('1マイクロメートルは、', '1000ぶんの1ミリ。'),
 news(('ティッシュの10ぶんの1ほど　新聞の文字が透けて読める', 1)),
 dr('both', '押す国と引く国'),
 CARD('どちらが優れているという', '話ではない。'),
 PH('jp_carpenters', text=T('なぜ日本だけが', '反対の向きを選んだのか')),
 PH('old_record', text=T('その答えを書いた', '古い記録は見当たらない')),
 CL('jp_build', text=T('いつから', '引くようになったのか')),
 pl('台に刃をはめた今の形のかんな', show=['台', '刃'], chip='none', pull=False),
 thin('髪の毛よりはるかに薄い削りくず'),
 PH('hero2', text=T('今回は', 'かんなが手前に引かれる謎')),
 CARD('少し長い話になる。'),
 CARD('腰を据えて', 'お聞きいただけると嬉しいです。'),
 COMMENT('チャンネル登録をお願いします', '気に入っていただけたら'),
 # 01 透ける削りくず (23-47)
 CH('01', '透ける削りくず', 'かんなとは何か'),
 PH('kanna_obj', text=T('まず', 'かんなとは何をする道具か')),
 CL('plane_work', start=10, text=T('木の表面を薄くはぎ取り', '平らに、滑らかに仕上げる')),
 pl(('刃先がほんのわずかだけ顔を出す', 1), show=['刃', '刃先'], hi=['刃先']),
 pl('出ている分だけ、木の肌がはがれる', show=['削りくず'], hi=['削りくず']),
 pl('台は樫の木が多い', show=['台'], hi=['台'], chip='none', pull=False),
 PH('oak', text=T('樫', '硬くて狂いの少ない木')),
 bl(),
 bl(hi=1),
 bl(hi=0),
 bl(('鋭くて折れにくい刃', 1)),
 pl('はめただけでは、まだ削れない', chip='none', pull=False, show=['刃']),
 pl('台の底が反っていれば、刃は均等に当たらない', sole=1, chip='broken'),
 pl(('髪の毛1本分の違いで、削りくずは途中で切れる', 1), chip='broken'),
 pl('底を削り直し、刃を研ぎ、木槌で叩いて調整', mallet=1, chip='none', pull=False),
 CL('craft_hands', text=T('道具を仕立てる手間が', '削る手間より長いことも')),
 PH('planed_wood', text=T('かんなで削った木の肌は', '紙やすりの面とは別物')),
 CARD('やすりは表面を', '細かく引っかいて平らにする。'),
 gr(('かんなは繊維を断ち切ってはがす', 1)),
 PH('shiny_wood', text=T('光を当てると', '鏡のように照り返す')),
 PH('wood_interior', text=T('水をはじきやすく', '汚れもつきにくいといわれる')),
 PH('west_japan', text=T('海の向こうでも', 'この削りくずは知られている')),
 news('薄い削りくずが向こうの景色を透かす'),
 PH('jp_plane_obj', text=T('英語でも', 'ジャパニーズプレーン')),
 PH('jp_carpenters2', text=T('では、この引くかんなは', 'いつから日本にあったのか')),
 # 02 槍の形のかんな (48-78)
 CH('02', '槍の形のかんな', '台がんなの前'),
 PH('horyuji', text=T('台のついたかんなは', '意外なほど新しい')),
 ktl(E1590),
 CARD('大工道具の博物館の紀要', '16世紀末の1点と17世紀初めの4点'),
 PH('sengoku', text=T('戦国の世が終わるころ', '今の形の祖先が姿を見せる')),
 CARD('それより前の大工は', '何で木を削っていたのか'),
 yari(('やりがんな', 1)),
 yari('長い柄の先に、槍の穂先のような反った刃'),
 yari(('台はない', 1)),
 yari('両手で握り、少しずつ表面をすくい取る'),
 PH('emaki_carp', text=T('古い時代の仕上げの道具は', 'ほぼこれだけ')),
 PH('horyuji2', text=T('法隆寺の柱', '台がんなより何百年も前')),
 PH('adze', text=T('やりがんなと', 'ちょうな（斧の一種）')),
 waves(('細かな波のような刃の跡', 1)),
 waves('斜めの光で、さざ波が立つ'),
 yari('仕上がりは使い手の腕にすべてがかかる'),
 CL('hands', text=T('刃の角度も深さも', '手首の加減ひとつ')),
 PH('big_temple', text=T('古代の大工は巨大な建物の', '柱を仕上げてきた')),
 flows(),
 PH('west_block', text=T('大陸の西側', '刃を木の箱に据えたかんな'), caption='15世紀ヨーロッパのかんな'),
 flows(hi=1),
 flows(hi=1, japan=1),
 CARD('台がんなが現れてからの', '変化は速かった。'),
 branch('17世紀から19世紀にかけて'),
 branch('平らに削る　溝を彫る　丸い面を仕上げる'),
 PH('toolbox', text=T('仕事ごとに専用のかんな', '道具箱は重くなっていった')),
 ktl(E1590, E1700),
 ktl(EHOR, E1590),
 dr('pull', ('手に入れたかんなを、手前に引いて使う', 1), hi=1),
 CARD('いつ、どうして', '向きが決まったのか。'),
 PH('old_doc', text=T('確かめる手がかりは', '驚くほど少ない')),
 # 03 刃と台を仕立てる (79-133)
 CH('03', '刃と台を仕立てる', '透ける削りくずまで'),
 PH('shavings2', text=T('引くかんなで', '透けるほど薄い削りくずを')),
 steps(),
 steps(hi=0),
 bl('熱した鉄に鋼を重ね、槌で叩いて延ばす', forge=1),
 CL('forge', text=T('温度が高すぎても', '低すぎてもいけない')),
 CL('forge2', start=8, text=T('炎の色を見て', '温度を読む')),
 bl('水に入れて急に冷やすと、鋼だけが硬くなる', quench=1),
 bl(('焼き入れ', 1), quench=1),
 steps(hi=1),
 stones('表と裏を、粗い砥石から細かい砥石へ'),
 ura(('大切なのは裏側', 1)),
 ura('わずかにくぼませ、縁だけが平ら'),
 PH('sharpen', text=T('細い縁を鏡のように', '刃先がまっすぐになる')),
 steps(hi=2),
 PH('oak2', text=T('樫の台は', '季節の湿り気で形を変える')),
 pl('定規で当たり、わずかな狂いを削り直す', sole=1, chip='none', pull=False),
 pl('台の底は、すべて平らではない', sole=1, chip='none', pull=False),
 pl(('刃の前後の数か所だけが木に触れる', 1), sole=1, chip='none', pull=False),
 steps(hi=3),
 pl('頭を木槌で軽く叩き、刃先を下へ送る', mallet=1, chip='none', pull=False),
 pl(('出しすぎ → 削りくずが厚く、肌が荒れる', 1), chip='thick'),
 pl(('出さなさすぎ → 何も削れない', 1), chip='none'),
 CARD('大会で競われるのは', '1000ぶんの数ミリの差'),
 steps(hi=4),
 CL('jp_plane2', start=10, text=T('両手で台を持ち', '体ごと後ろへ引く')),
 pl(('途中で止まれば、削りくずは切れる', 1), chip='broken'),
 pl(('速さが変われば、厚みが変わる', 1), chip='thick'),
 CL('plane_work2', start=4, text=T('最初から最後まで', '同じ力、同じ速さで')),
 steps(hi=[0, 1, 2, 3, 4]),
 steps(hi=[0, 1, 2, 3, 4]),
 PH('master', text=T('これほど細かな仕組みを', '1人が一代で思いつけたか')),
 CARD('現代の研究も、', 'かんなの仕組みに目を向けてきた。'),
 CL('lab', text=T('大学の研究室で', '削りくずを顕微鏡で')),
 pl('刃の角度や刃口の幅を変えて測る', show=['刃口'], hi=['刃口']),
 pl(('刃口：刃の前にある細いすき間', 1), show=['刃口'], hi=['刃口']),
 pl('刃口が狭いほど、繊維が裂けにくい', show=['刃口'], hi=['刃口']),
 gr('木には繊維の向きがある'),
 gr('向きに逆らうと、繊維がめくれ上がる', against=1),
 gr(('逆目（さかめ）', 1), against=1),
 pl(('裏金：刃の上に重ねるもう1枚の金具', 1), cap=1, show=['裏金'], hi=['裏金']),
 gr('西洋のかんなに学んだ工夫　逆目を起こしにくい', against=1, cap=1),
 pl(('それより前は、刃が1枚だけ', 1), show=['刃'], hi=['刃']),
 PH('meiji_carp', text=T('明治の終わりごろ', '腕の良い大工が不足')),
 gr('熟練の勘に頼らなくても、逆目を抑える', against=1, cap=1),
 CARD('道具の形の変化を', 'たどった研究者もいる。'),
 PH('edo_tools', text=T('江戸時代の後期から末期', '刃先は丸みからまっすぐへ')),
 CARD('刃先がまっすぐになれば、', '削った面も平らにそろう。'),
 PH('edo_carp', text=T('大工たちは時代ごとに', '刃の形を作り替えてきた')),
 PH('shiny_wood2', text=T('削り肌の光り方は', '刃1枚のほうが良い？')),
 pl('刃と刃口の加減で、仕上がりは大きく変わる', show=['刃', '刃口']),
 CARD('研究が明らかにしたのは、', 'どう削れば滑らかになるか。'),
 dr('both', ('なぜ日本のかんなは引くようになったのか', 1)),
 CARD('その問いに、', '実験だけで答えは出せない。'),
 th4(),
 # 04 足で踏ん張る体 (134-156)
 CH('04', '足で踏ん張る体', '説 1'),
 th4(hi=0),
 dr('both', ('引く力のほうが細かく加減しやすい？', 1), hi=1),
 CARD('2019年の教育学の論文に', 'こんな考え方が紹介されている'),
 PH('west_body', text=T('西洋', '体を伸ばし、力を前へ放つ')),
 PH('jp_body', text=T('東洋　足の裏を地につけ', '腰を落として引き寄せる')),
 dr('both', ('力を細かく調整する道具では、引くほうが向く', 1), hi=1),
 CARD('たしかに、', '引く動きには利点がある。'),
 dr('push', '道具が体から離れ、刃が見えにくい', hi=0),
 dr('pull', ('道具が目の下へ近づいてくる', 1), hi=1),
 pl('削りくずを見ながら、手首と腰で加減する', show=['削りくず'], hi=['削りくず']),
 CL('workshop', start=15, text=T(None, '冬の朝の作業場')),
 CL('jp_plane3', start=5, text=T('若い弟子が板の前に立ち', 'かんなを引いている')),
 pl(('削りくずは途中で切れる', 1), chip='broken'),
 PH('master2', text=T('親方は何も言わず', '弟子の足もとを指でさす')),
 PH('stance', text=T('両足を開き、膝を少し曲げ', 'かかとに重みを移す')),
 pl(('板の端まで1本につながって、ふわりと丸まる', 1)),
 WK(1, '足で踏ん張る体', 'だが、この説にも', '弱点がある。'),
 WK(1, '足で踏ん張る体', '体の使い方の違いは、', '文化を大きくとらえた考え方。'),
 WK(1, '足で踏ん張る体', '本当に細かく加減できるのか、', '測って確かめた結果はない。'),
 PH('china_carp', text=T('同じ東洋の大陸でも', '押して使うかんなが多い')),
 PH('tsuki', text=T('日本にも昔は', '突きがんな（押して使う）')),
 th4(hi=0),
 # 05 床の上の仕事場 (157-179)
 CH('05', '床の上の仕事場', '説 2'),
 th4(hi=1),
 low('昔の日本の大工は、低い位置で仕事をした？', hi=0),
 PH('floor_life', text=T('日本の暮らしは', '床や地面に近いところで')),
 PH('floor_work', text=T('畳や板の間に座り', '土間にしゃがんで仕事をした')),
 low('材木を地面近くに置いて向かうことが多かった', hi=0),
 PH('kasuga', text=T('春日権現験記絵', '鎌倉時代の終わり近く')),
 PH('kasuga2', text=T('当時の建築の技を', '正確に描いた絵')),
 yari('低い姿勢のまま、刃先を手前へすくう？'),
 low('座ったりしゃがんだりしては、押しにくい', hi=0),
 low(('体のほうへ引き寄せるほうが力が入る', 1), hi=0),
 dr('pull', ('新しい道具も、同じ動きのまま引いて使った？', 1), hi=1),
 CL('temple', text=T(None, '夕暮れの寺の境内')),
 PH('emaki_carp2', text=T('地面に置いた太い材木', 'またがるように腰を下ろす')),
 yari('柄を両手で握り、ゆっくりと手前に引き寄せる'),
 yari('薄い木片が1枚、また1枚と'),
 waves(('柱の肌に細い波の模様', 1)),
 WK(2, '床の上の仕事場', 'だが、この説にも', '弱点がある。'),
 PH('kasuga3', text=T('古い絵巻が描くのは', 'ある現場の一場面')),
 WK(2, '床の上の仕事場', 'どちらの向きに動かしたか、', '絵だけでは決められない。'),
 low('江戸時代以降、立って作業する場面も多かった', hi=1),
 low(('立って仕事をしても、かんなは引くまま', 1), hi=1),
 th4(hi=1),
 # 06 柔らかい木と厚い刃 (180-202)
 CH('06', '柔らかい木と厚い刃', '説 3'),
 th4(hi=2),
 CARD('日本の木と日本の刃物が', '引いて削ることを求めた'),
 PH('hinoki', text=T('日本の古い建物は', 'ヒノキやスギ')),
 PH('sugi', text=T('針葉樹　木目がまっすぐで', '比べれば軟らかい')),
 gr('加減を誤れば、刃が食い込み、繊維がつぶれる', against=1),
 dr('both', ('引いて細かく加減するほうが、きれいに仕上がる？', 1), hi=1),
 bl('刃の作りも関わっている'),
 bl(('西洋のものより厚く、ずっしりと重い', 1)),
 ura('研ぎやすく、刃先をごく細く鋭く'),
 pl('刃が木に当たる様子を目で追える使い方', show=['刃先'], hi=['刃先']),
 dr('pull', ('引けば、刃が自分のほうへ近づく', 1), hi=1),
 CL('forge3', text=T(None, '鍛冶場の昼下がり')),
 PH('blade_obj', text=T('打ち上がったばかりの刃を', '若い大工に手渡す')),
 ura(('刃の裏を光にかざし、くぼみの縁をなぞる', 1)),
 PH('hinoki_wood', text=T('ヒノキの端材に当てて', '引いてみる')),
 news(('向こうが透けるほどの削りくず', 1)),
 CL('forge4', start=6, text=T('鍛冶は黙ってうなずき', '次の刃を炉へ')),
 WK(3, '柔らかい木と厚い刃', 'だが、この説にも', '弱点がある。'),
 PH('europe_wood', text=T('ヨーロッパでも', 'マツなどの針葉樹')),
 WK(3, '柔らかい木と厚い刃', '軟らかい木を削るのは、', '日本だけの事情ではない。'),
 WK(3, '柔らかい木と厚い刃', '張り合わせる技と引くかんな、', 'どちらが先かもはっきりしない。'),
 th4(hi=2),
 # 07 引いて切る道具たち (203-228)
 CH('07', '引いて切る道具たち', '説 4'),
 th4(hi=3),
 tools(),
 sw('pull', hi=1),
 sw('push', hi=0),
 sw('both', ('かんなと同じく、向きが逆', 1)),
 saw(),
 saw(hi=0),
 saw(hi=1),
 saw(('切り口が細く、木の無駄も少ない', 1), hi=1),
 PH('saw_print', text=T('引く動きに慣れた大工', 'かんなも同じ向きで')),
 tools('同じ体の流れの中で使えるように'),
 tools(('1日中働いても疲れにくい', 1)),
 PH('toolbox2', text=T('日本の大工道具は', '引く道具の体系として育った')),
 CL('workshop2', text=T(None, '雨の日の作業場')),
 PH('tools_row', text=T('親方が床に道具を並べ', '弟子に1本ずつ持たせる')),
 tools(('のこぎりを引く', 1), hi=0),
 tools(('かんなを引く', 1), hi=1),
 tools(('けびき：線を引く道具も手前へ', 1), hi=3),
 CL('craft_hands2', text=T('弟子は途中で', '気づいたように顔を上げる')),
 tools(('どの道具も自分のほうへ向かって働く', 1)),
 WK(4, '引いて切る道具たち', 'だが、この説にも', '弱点がある。'),
 saw('のこぎりは、薄い刃を曲げないためと説明がつく', hi=1),
 WK(4, '引いて切る道具たち', 'かんなには、同じわかりやすい', '事情が見当たらない。'),
 WK(4, '引いて切る道具たち', 'のこぎりとかんな、', 'どちらが先に引くようになったのか。'),
 th4(hi=3),
 # 08 決着はついていない (229-245)
 CH('08', '決着はついていない', '4つの説'),
 th4(),
 th4(hi=0),
 th4(hi=1),
 th4(hi=2),
 th4(hi=3),
 CARD('おそらく、', 'どれか1つではないのだろう。'),
 roots(hi=[0, 1]),
 roots(hi=[2, 3]),
 roots(hi=[0, 1, 2, 3]),
 roots(hi=[0, 1, 2, 3]),
 CARD('それでも、', 'わからないことは多い。'),
 ktl(E1590),
 dr('both', ('伝わったときは押していたのか、最初から引いていたのか', 1)),
 ktl(E1590),
 CARD('諸説あり、', 'まだ解明されていない。'),
 PH('horyuji3', text=T('これが今', '誠実に言えることの全て')),
 # 09 今も鍛冶の町で (246-290)
 CH('09', '今も鍛冶の町で', '三木'),
 MP(KINKI, kicker='兵庫県の三木', pins=[PL(MIKI, '三木', 1, hi=True), PL(HORYU, '法隆寺', 1)], caption='大工道具の町'),
 PH('hideyoshi', text=T('羽柴秀吉の軍勢が', '三木の城を攻めた')),
 CL('jp_build2', text=T('復興のため', '大工と鍛冶が集まった')),
 PH('smith', text=T('三木の金物の', '始まりとされる')),
 ktl(E1996),
 CARD('のこぎり・のみ・かんな', '左官のこて・小刀'),
 bl(('今も、鋼と鉄を張り合わせる昔ながらの技', 1)),
 CARD('だが、', '道のりは平らではなかった。'),
 CL('power', text=T('明治に西洋の道具', '昭和に電動のかんな')),
 CL('sawmill', text=T(None, '工場で削り終えた木材')),
 CL('jp_build3', start=25, text=T('現場でかんなを引く場面は', 'ずいぶん減った')),
 CL('forge5', start=3, text=T('刃を打つ鍛冶も', '台を作る職人も少なく')),
 CARD('それでも、', '引くかんなの技は途切れていない。'),
 PH('shavings3', text=T('削りくずの全国大会', '全国から数百人が集まる')),
 CARD('2026年の大会の案内', 'およそ400人が集まる見込み'),
 thin(('2マイクロメートルに達することも', 1), items=[{'n': 'ティッシュ1枚', 'v': 10}, {'n': '削りくず', 'v': .7, 'sub': 'わずか2マイクロメートルも', 'hi': 1}]),
 news(('光にかざして目を細める', 1)),
 PH('temple_repair', text=T('古い寺社の修理の現場', '今もやりがんな')),
 waves(('機械では出せない柔らかな波', 1)),
 PH('museum', text=T('神戸には', '大工道具の博物館')),
 CL('jp_plane4', start=12, text=T(None, '体のほうへ静かに引き寄せる')),
 PH('edo_carp2', text=T('その姿は何百年前の大工と', 'ほとんど変わらない')),
 PH('toolbox3', text=T('昔の家には', '大工道具の箱が1つ')),
 PH('old_plane', text=T('押し入れの奥に', '黒ずんだ木の台のかんな')),
 PH('house_door', text=T('建てつけの悪い戸を外し', '縁を少しだけ削る')),
 CARD('そんな光景を', '覚えているかたもいるだろう。'),
 PH('wood_interior2', text=T(None, '削りたての木の匂い')),
 PH('room', text=T('あなたの部屋の柱や床板も', 'どこかで誰かが削ったもの')),
 PH('planed_wood2', text=T('かんなで仕上げた木は', 'しっとりと手に吸いつく')),
 CARD('住む人がその手間に', '気づくことはまずない。'),
 CARD('すごいと声高に', '言う必要はないのかもしれない。'),
 PH('shavings4', text=T('透けるほど薄い削りくずは', '掃き集められて消えていく')),
 PH('shiny_pillar', text=T('残るのは', '静かに光る木の肌だけ')),
 th4(kicker='あなたはどの説が真実に近いと思うか'),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=0),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=1),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=2),
 th4(kicker='あなたはどの説が真実に近いと思うか', hi=3),
 COMMENT('あなたのお考えをお聞かせください', 'よろしければコメント欄で'),
 COMMENT('お話も楽しみにお待ちしています', '大工仕事をしてこられたかた、家族がかんなを引く姿を覚えているかた'),
 PH('pillar', text=T('古い柱や白木の家具を', '指でなでてみてください')),
 waves(('誰かが引き寄せた1本の刃の跡', 1)),
 COMMENT('高評価とチャンネル登録をお願いします', '次の物語をつむぐ力になります'),
 PH('end', text=T('それではまた', '次の謎でお会いしましょう')),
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
CHK = {23: '01', 48: '02', 79: '03', 134: '04', 157: '05', 180: '06', 203: '07', 229: '08', 246: '09'}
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
ALWAYS = {'timeline', 'bars', 'aizome', 'kanna'}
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
       'title': '日本のかんな　なぜ手前に引くのか', 'title_en': 'The Japanese Plane: Why Pull?', 'chapter_label': 'CHAPTER',
       'credits': ['地図　Natural Earth',
                   '写真・絵画・版画　' + '、'.join(artists[:8]) + 'ほか',
                   '　（パブリックドメイン・CC0）',
                   '映像　' + re.sub(r'（パブリックドメイン）|、パブリックドメイン', '', CLIPCRED),
                   '　（いずれもパブリックドメイン）',
                   '　写真・映像は参考の資料で、台本が名指しする道具や場所そのものではないものを含みます',
                   '音声　VOICEVOX:青山龍星',
                   'かんなの断面・刃・木の繊維・のこぎり・道具の向きの図は、',
                   '台本の説明をもとにした模式図です。',
                   '色や形、大きさは目安です。'],
       'scenes': S}
json.dump(out, open('scenes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(S), 'scenes', dict(Counter(s['layout'] for s in S)), sum(1 for s in S if s.get('cont')), 'cont')
