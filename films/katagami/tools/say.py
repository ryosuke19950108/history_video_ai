import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('白子', 'シロコ'), ('寺家', 'ジケ'), ('孫七', 'マゴシチ'), ('不断桜', 'ふだんざくら'), ('正倉院', 'しょうそういん'),
         ('突彫り', 'ツキボリ'), ('彫り手', 'ほりて'), ('型売り', 'かたうり'), ('彫ろう', 'ほろう'), ('柄', 'がら'),
         ('日本', 'にほん'), ('天日', 'てんぴ'), ('証し', 'あかし'), ('札', 'ふだ'), ('やすり', 'ヤスリ'),
         ('その間に', 'そのあいだに'), ('後の時代', 'のちのじだい'), ('母や祖母', 'ハハやソボ'),
         ('そろえるこつ', 'そろえるコツ'), ('作る人がいなければ', 'つくるひとがいなければ'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'(?<!京)都', 'みやこ', t)
    return t
