import re
def say(i, t):
    # readings VOICEVOX gets wrong even with the dictionary (checked against the kana output)
    for a, b in (('大陸の縁', '大陸のふち'), ('が混じる', 'がまじる'), ('同じ力が', 'おなじちからが'), ('灯りの下', 'あかりの下'), ('その間の', 'そのあいだの'),
                 ('知る人が', 'しるひとが'), ('表に立つ', 'おもてに立つ')):
        t = t.replace(a, b)
    t = re.sub(r'(?<!京)都(?!合)', 'みやこ', t)
    t = re.sub(r'日本(?!書紀)', 'にほん', t)
    return t
