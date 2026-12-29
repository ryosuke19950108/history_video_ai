import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('つきざという', 'ツキザ、という'), ('つきざ', 'ツキザ'), ('弦も', 'げんも'), ('弦の', 'げんの'), ('陳という', 'ちんという'), ('乳と呼ばれる', 'ちとよばれる'),
         ('中から鐘', 'なかからかね'), ('鋳物師', 'いもじ'), ('名鐘', 'めいしょう'), ('作り手', 'つくりて'), ('裾の縁', 'すそのふち'),
         ('おうしきちょう', 'オウシキチョウ'), ('その間だけ', 'そのあいだだけ'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    return t
