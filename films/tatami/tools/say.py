import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('正倉院', 'ショウソウイン'), ('畳縁', 'たたみべり'), ('畳床', 'タタミドコ'), ('中の床', 'なかのとこ'), ('御床', 'ごしょう'), ('菅を', 'すがを'),
         ('長い辺', 'ながいへん'), ('綿のような', 'わたのような'), ('都', 'みやこ'), ('木の札', '木のふだ'), ('初めの札', 'はじめのふだ'), ('絵札', 'えふだ'),
         ('秦刀良', 'はたのとら'), ('麻布', 'あさの布'), ('出たい草', 'でたイグサ'), ('束ねたい草', 'たばねたイグサ'), ('作り手', 'つくりて'),
         ('縁の柄', 'へりのがら'), ('八代', 'やつしろ'), ('夏の盛り', 'なつのさかり'), ('証し', 'あかし'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'(?<![公発畳])表(?!面)', 'おもて', t)
    t = t.replace('縁', 'へり')
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    return t
