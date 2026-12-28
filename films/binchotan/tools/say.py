import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('黒炭', 'くろずみ'), ('炭琴', 'たんきん'), ('備中屋の備と', 'びっちゅうやの、び、と'), ('長左衛門の長', 'チョーザエモンの、ちょう'),
         ('長左衛門', 'チョーザエモン'), ('締まらない', 'しまらない'), ('馬目', 'うばめ'), ('河岸', 'かし'), ('買う人が', 'かうひとが'),
         ('証し', 'あかし'), ('その下で', 'そのしたで'), ('熊野炭', 'くまのずみ'), ('黄色', 'きいろ'), ('1つ通った', 'ひとつとおった'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    return t
