import re
# readings for VOICEVOX (the subtitles keep the script's own words); longer keys first where they overlap
PAIRS = (('漆喰', 'しっくい'), ('垂れて', 'たれて'), ('高松塚', 'たかまつづか'), ('筋が通って', 'すじがとおって'),
         ('鹿の角', 'しかのつの'), ('普請場', 'ふしんば'), ('作る人が', 'つくるひとが'), ('家に蔵が', 'いえにくらが'),
         ('証し', 'あかし'), ('貝灰', 'カイバイ'))
def say(i, t):
    for a, b in sorted(PAIRS, key=lambda p: -len(p[0])): t = t.replace(a, b)
    t = re.sub(r'日本(?!橋)', 'にほん', t)
    t = re.sub(r'(?<![南ち])米(?!袋)', 'こめ', t)
    return t
