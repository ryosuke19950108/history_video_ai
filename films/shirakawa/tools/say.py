import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('茅場', 'かやば'), ('茅', 'カヤ'), ('大屋根', 'おおやね'), ('日本中', 'にほんじゅう'), ('日本', 'にほん'),
         ('カリヤス', 'かりやす'), ('縄とネソである', '縄と、ねそである'), ('ネソ', 'ねそ'), ('証し', 'あかし'),
         ('ほとんど下へ', 'ほとんど したへ'), ('1つ下の', 'ひとつ したの'), ('95万棟', 'きゅうじゅうごまんとう'),
         ('塩硝', 'えんしょう'), ('和田家', 'わだけ'), ('床板', 'ゆかいた'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    return t
